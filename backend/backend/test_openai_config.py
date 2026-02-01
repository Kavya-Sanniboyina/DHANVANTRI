"""
Test script to verify OpenAI integration
Run this to check if your OpenAI API key is configured correctly
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_openai_config():
    print("=" * 60)
    print("🔍 Testing OpenAI Configuration")
    print("=" * 60)
    
    # Check environment variables
    api_key = os.getenv("OPENAI_API_KEY", "")
    model_type = os.getenv("AI_MODEL_TYPE", "local")
    model_name = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
    
    print(f"\n📋 Configuration:")
    print(f"   AI_MODEL_TYPE: {model_type}")
    print(f"   OPENAI_MODEL: {model_name}")
    
    if api_key and api_key != "your-openai-api-key-here":
        print(f"   OPENAI_API_KEY: {api_key[:10]}...{api_key[-4:]} ✅")
    else:
        print(f"   OPENAI_API_KEY: Not configured ❌")
        print("\n⚠️  Please add your OpenAI API key to .env file")
        return False
    
    # Check if openai package is installed
    print(f"\n📦 Checking dependencies...")
    try:
        import openai
        print(f"   openai package: Installed ✅ (version {openai.__version__})")
    except ImportError:
        print(f"   openai package: Not installed ❌")
        print("\n⚠️  Run: pip install openai")
        return False
    
    # Test API connection
    if model_type == "openai":
        print(f"\n🔌 Testing OpenAI API connection...")
        try:
            openai.api_key = api_key
            
            # Simple test request
            response = openai.ChatCompletion.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": "Say 'Hello' if you can hear me."}
                ],
                max_tokens=10
            )
            
            result = response.choices[0].message.content
            print(f"   API Response: '{result}' ✅")
            print(f"\n✅ OpenAI API is configured correctly!")
            print(f"🚀 Fast AI responses are enabled!")
            return True
            
        except Exception as e:
            print(f"   API Error: {str(e)} ❌")
            print(f"\n⚠️  Common issues:")
            print(f"   - Invalid API key")
            print(f"   - No credits/billing not set up")
            print(f"   - Rate limit exceeded")
            print(f"\n   Visit: https://platform.openai.com/account/billing")
            return False
    else:
        print(f"\n💡 AI_MODEL_TYPE is set to 'local'")
        print(f"   Change to 'openai' in .env to use OpenAI API")
        return True

if __name__ == "__main__":
    success = test_openai_config()
    
    print("\n" + "=" * 60)
    if success:
        print("✅ All checks passed! You're ready to go!")
    else:
        print("❌ Configuration incomplete. Please fix the issues above.")
    print("=" * 60)
