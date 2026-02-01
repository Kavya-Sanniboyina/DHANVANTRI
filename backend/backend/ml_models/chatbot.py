import torch
import threading
from typing import List, Dict, Iterator, AsyncIterator
import json
import asyncio
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Global flag to check if transformers is available
TRANSFORMERS_AVAILABLE = False
try:
    from transformers import AutoModelForCausalLM, AutoTokenizer, TextIteratorStreamer
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    print("Warning: 'transformers' library not found. Local model will not be available.")

# Check if OpenAI is available
OPENAI_AVAILABLE = False
try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    print("Warning: 'openai' library not found. Install with: pip install openai")

import warnings
warnings.filterwarnings("ignore", category=UserWarning)

# Import simple fallback chatbot
try:
    from ml_models.simple_chatbot import SimpleFallbackChatbot
    SIMPLE_CHATBOT_AVAILABLE = True
except ImportError:
    print("Warning: Simple fallback chatbot not available")
    SIMPLE_CHATBOT_AVAILABLE = False

class DhanvantariChatbot:
    def __init__(self):
        # Configuration from environment
        self.ai_model_type = os.getenv("AI_MODEL_TYPE", "local").lower()
        self.openai_api_key = os.getenv("OPENAI_API_KEY", "")
        self.openai_model = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
        
        # Local model configuration
        self.model_name = "Qwen/Qwen2.5-0.5B-Instruct"
        self.model = None
        self.tokenizer = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.is_loading = False
        self.use_simple_fallback = False
        
        # Initialize simple fallback chatbot (always available)
        if SIMPLE_CHATBOT_AVAILABLE:
            self.simple_chatbot = SimpleFallbackChatbot()
            print("✅ Simple fallback chatbot ready (instant responses)")
        else:
            self.simple_chatbot = None
        
        # Initialize based on configuration
        if self.ai_model_type == "openai":
            if OPENAI_AVAILABLE and self.openai_api_key and self.openai_api_key != "your-openai-api-key-here":
                openai.api_key = self.openai_api_key
                print(f"✅ OpenAI API configured with model: {self.openai_model}")
                print("🚀 Fast AI responses enabled!")
            else:
                print("⚠️ OpenAI API key not configured.")
                # Fallback priority: Simple Chatbot (Fast) -> Heavy Model (Slow)
                if SIMPLE_CHATBOT_AVAILABLE:
                    print("💡 Switching to Instant Ayurvedic Engine (Free & Fast)")
                    self.use_simple_fallback = True
                else:
                    threading.Thread(target=self._load_model, daemon=True).start()
        else:
            # AI_MODEL_TYPE = local
            # User wants "Fast & Free" -> Use simple chatbot primarily
            if SIMPLE_CHATBOT_AVAILABLE:
                print("🚀 Instant Ayurvedic Engine activated (Fast & Free)")
                self.use_simple_fallback = True
                
                # Optionally try to load heavy model in background purely for future use? 
                # For now, let's stick to simple to guarantee speed.
            elif TRANSFORMERS_AVAILABLE:
                threading.Thread(target=self._load_model, daemon=True).start()
            else:
                print("❌ No AI backend available.")

    def _load_model(self):
        """Load local AI model (fallback option)"""
        if not TRANSFORMERS_AVAILABLE:
            return
            
        try:
            self.is_loading = True
            print(f"Loading local AI model {self.model_name} on {self.device}...")
            
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModelForCausalLM.from_pretrained(
                self.model_name, 
                torch_dtype=torch.float32, 
                low_cpu_mem_usage=True
            ).to(self.device)
            
            print(f"✅ Local AI model ({self.model_name}) loaded successfully!")

        except Exception as e:
            print(f"❌ Failed to load local AI model: {e}")
            print("Please ensure you have an internet connection for the first run to download the model.")
        finally:
            self.is_loading = False

    def is_ready(self):
        """Check if chatbot is ready to respond"""
        if self.use_simple_fallback and self.simple_chatbot:
            return True
        if self.ai_model_type == "openai":
            return OPENAI_AVAILABLE and self.openai_api_key and self.openai_api_key != "your-openai-api-key-here"
        else:
            return self.model is not None and self.tokenizer is not None

    async def _generate_openai_stream(self, messages: List[Dict[str, str]]) -> AsyncIterator[str]:
        """Generate streaming response using OpenAI API (FAST)"""
        try:
            # Add Ayurvedic system prompt
            system_prompt = {
                "role": "system", 
                "content": "You are Dhanvantri AI, a specialized Ayurvedic and health assistant. Give brief, immediate, and direct solutions. Focus on herbal remedies, diet, and lifestyle. If asked about a medicine, explain its use and suggest an Ayurvedic alternative. Be concise and practical."
            }
            
            cleaned_messages = [m for m in messages if m['role'] in ['user', 'assistant', 'system']]
            if not any(m['role'] == 'system' for m in cleaned_messages):
                cleaned_messages.insert(0, system_prompt)
            
            # Use OpenAI streaming API
            response = await asyncio.to_thread(
                openai.ChatCompletion.create,
                model=self.openai_model,
                messages=cleaned_messages,
                temperature=0.7,
                max_tokens=512,
                stream=True
            )
            
            for chunk in response:
                if hasattr(chunk.choices[0].delta, 'content'):
                    content = chunk.choices[0].delta.content
                    if content:
                        yield content
                        
        except Exception as e:
            print(f"OpenAI API error: {e}")
            yield f"\n[Error: {str(e)}. Please check your OpenAI API key and credits.]"

    async def _generate_local_stream(self, messages: List[Dict[str, str]]) -> AsyncIterator[str]:
        """Generate streaming response using local model (SLOWER but FREE)"""
        try:
            # Add Ayurvedic system prompt
            system_prompt = {
                "role": "system", 
                "content": "You are Dhanvantri AI, a specialized Ayurvedic and health assistant. Give brief, immediate, and direct solutions. Focus on herbal remedies, diet, and lifestyle. If asked about a medicine, explain its use and suggest an Ayurvedic alternative."
            }
            
            cleaned_messages = [m for m in messages if m['role'] in ['user', 'assistant', 'system']]
            if not any(m['role'] == 'system' for m in cleaned_messages):
                cleaned_messages.insert(0, system_prompt)

            model_inputs = self.tokenizer.apply_chat_template(
                cleaned_messages, 
                tokenize=True, 
                add_generation_prompt=True, 
                return_tensors="pt"
            ).to(self.device)

            streamer = TextIteratorStreamer(self.tokenizer, skip_prompt=True, skip_special_tokens=True)
            
            generation_kwargs = dict(
                input_ids=model_inputs,
                streamer=streamer,
                max_new_tokens=256, 
                do_sample=True,
                temperature=0.4,
                top_p=0.9,
                repetition_penalty=1.1
            )

            # Generate in a separate thread
            thread = threading.Thread(target=self.model.generate, kwargs=generation_kwargs)
            thread.start()

            # Yield tokens immediately
            for new_text in streamer:
                if new_text:
                    yield new_text
                    await asyncio.sleep(0.01)

        except Exception as e:
            print(f"Local model error: {e}")
            yield f"\n[Error generating response: {str(e)}]"

    async def generate_response_stream(self, messages: List[Dict[str, str]]) -> AsyncIterator[str]:
        """
        Generates a streaming response for the given messages.
        Uses OpenAI API if configured (FAST), simple fallback (INSTANT), or local model (SLOWER).
        """
        if self.is_loading:
            yield "Dhanvantri AI is currently initializing its knowledge base. Please wait a few seconds..."
            return

        # Use simple fallback if enabled
        if self.use_simple_fallback and self.simple_chatbot:
            async for token in self.simple_chatbot.generate_response_stream(messages):
                yield token
            return

        if not self.is_ready():
            # If nothing is ready, try simple fallback as last resort
            if SIMPLE_CHATBOT_AVAILABLE and self.simple_chatbot:
                print("💡 Falling back to simple chatbot")
                async for token in self.simple_chatbot.generate_response_stream(messages):
                    yield token
                return
            yield "Dhanvantri AI is currently offline. Please configure OpenAI API key or wait for local model to load."
            return

        # Route to appropriate backend
        if self.ai_model_type == "openai" and OPENAI_AVAILABLE:
            async for token in self._generate_openai_stream(messages):
                yield token
        else:
            async for token in self._generate_local_stream(messages):
                yield token
