"""
Lightweight fallback chatbot for immediate use
Uses rule-based responses for common Ayurvedic queries
"""

from typing import List, Dict, AsyncIterator
import asyncio
import re
import random

class SimpleFallbackChatbot:
    """
    Simple rule-based chatbot for immediate responses
    No model download required - works instantly!
    """
    
    def __init__(self):
        self.knowledge_base = {
            # Common symptoms and remedies
            "headache": {
                "remedies": [
                    "🌿 Apply sandalwood paste on forehead",
                    "🍵 Drink ginger tea with honey",
                    "💆 Massage temples with peppermint oil",
                    "🧘 Practice deep breathing exercises",
                    "💧 Stay hydrated - drink warm water"
                ],
                "herbs": ["Brahmi", "Shankhpushpi", "Jatamansi"]
            },
            "cold": {
                "remedies": [
                    "🍵 Tulsi (Holy Basil) tea with honey",
                    "🌶️ Ginger and turmeric milk (Haldi doodh)",
                    "💨 Steam inhalation with eucalyptus",
                    "🍯 Honey with black pepper powder",
                    "🌿 Chew raw garlic cloves"
                ],
                "herbs": ["Tulsi", "Ginger", "Turmeric", "Black Pepper"]
            },
            "cough": {
                "remedies": [
                    "🍯 Honey with warm water",
                    "🌿 Tulsi leaves with ginger tea",
                    "🥛 Turmeric milk before bed",
                    "🍋 Lemon juice with honey",
                    "🌶️ Black pepper and honey mixture"
                ],
                "herbs": ["Tulsi", "Mulethi (Licorice)", "Vasaka"]
            },
            "sleep|insomnia": {
                "remedies": [
                    "🥛 Warm milk with nutmeg before bed",
                    "🧘 Meditation and deep breathing",
                    "💆 Oil massage on feet and scalp",
                    "🌿 Ashwagandha tea in evening",
                    "📵 Avoid screens 1 hour before sleep"
                ],
                "herbs": ["Ashwagandha", "Brahmi", "Jatamansi", "Shankhpushpi"]
            },
            "digestion|acidity|stomach": {
                "remedies": [
                    "🌿 Drink cumin water (jeera water)",
                    "🍋 Lemon water in morning",
                    "🥥 Coconut water for cooling",
                    "🌱 Fennel seeds after meals",
                    "🍃 Mint and coriander chutney"
                ],
                "herbs": ["Triphala", "Ajwain", "Jeera", "Fennel"]
            },
            "immunity|weak": {
                "remedies": [
                    "🍯 Chyawanprash daily",
                    "🥛 Turmeric milk (Haldi doodh)",
                    "🌿 Tulsi leaves daily",
                    "🍋 Amla juice in morning",
                    "🧘 Regular yoga and pranayama"
                ],
                "herbs": ["Ashwagandha", "Tulsi", "Amla", "Giloy"]
            },
            "stress|anxiety": {
                "remedies": [
                    "🧘 Practice meditation daily",
                    "🌿 Ashwagandha tea",
                    "🍵 Brahmi tea for calmness",
                    "💆 Head massage with coconut oil",
                    "🌅 Morning sun exposure"
                ],
                "herbs": ["Ashwagandha", "Brahmi", "Jatamansi", "Shankhpushpi"]
            },
            "joint|pain|arthritis": {
                "remedies": [
                    "🌿 Turmeric with warm milk",
                    "💆 Massage with sesame oil",
                    "🧘 Gentle yoga and stretching",
                    "🌶️ Ginger tea regularly",
                    "♨️ Warm compress on joints"
                ],
                "herbs": ["Shallaki", "Guggulu", "Ashwagandha", "Turmeric"]
            },
            "itching|rash|skin": {
                "remedies": [
                    "🌿 Apply Neem paste on affected area",
                    "🥥 Coconut oil massage for dryness",
                    "🛁 Bath with oatmeal or baking soda",
                    "🌿 Aloe Vera gel for cooling relief",
                    "🧴 Sandalwood paste application"
                ],
                "herbs": ["Neem", "Manjistha", "Turmeric", "Aloe Vera"]
            },
            "snoring|sleep_apnea": {
                "remedies": [
                    "👃 Nasya (2 drops of ghee in nostrils at night)",
                    "🌬️ Steam inhalation with eucalyptus",
                    "🛌 Sleep on your side, not back",
                    "📉 Weight management (Kapha reduction)",
                    "🥛 Warm turmeric milk before bed"
                ],
                "herbs": ["Pippali", "Ginger", "Tulsi", "Ashwagandha"]
            },
            "infection|fever|flu": {
                "remedies": [
                    "🌿 Giloy juice or decoction",
                    "🍯 Honey and ginger mixture",
                    "🍵 Tulsi and black pepper tea",
                    "🥘 Light diet (Khichdi)",
                    "🛌 Adequate rest and hydration"
                ],
                "herbs": ["Giloy", "Tulsi", "Neem", "Kalmegh"]
            }
        }
        
        self.severity_keywords = [
            "chest pain", "breathing difficulty", "unconscious", "bleeding", "severe", 
            "heart attack", "stroke", "emergency", "suicide", "broken", "fracture",
            "vomiting blood", "fainted", "poison"
        ]
        
        self.general_tips = [
            "🌅 Wake up early (Brahma Muhurta)",
            "🧘 Practice yoga and pranayama daily",
            "🥗 Eat fresh, seasonal, sattvic foods",
            "💧 Drink warm water throughout day",
            "😴 Sleep by 10 PM for best health",
            "🚫 Avoid processed and stale foods",
            "🌿 Use herbs like Turmeric and Jeera daily"
        ]
    
    def is_ready(self):
        return True
    
    async def generate_response_stream(self, messages: List[Dict[str, str]]) -> AsyncIterator[str]:
        """Generate compassionate, doctor-style Ayurvedic responses"""
        
        # Get the last user message
        user_message = ""
        for msg in reversed(messages):
            if msg.get('role') == 'user':
                user_message = msg.get('content', '').lower()
                break
        
        if not user_message:
            yield "🙏 **Namaste! I am Vaidya Dhanvantari.**\n\nI am here to understand your body's constitution and guide you back to health using nature's wisdom.\n\nHow may I serve your health today?"
            return

        # 1. EMERGENCY CHECK
        if any(keyword in user_message for keyword in self.severity_keywords):
            yield "🚨 **URGENT MEDICAL NOTICE** 🚨\n\n"
            yield "My dear friend, the symptoms you are describing ('" + user_message[:50] + "...') indicate a critical condition.\n\n"
            yield "**As an AI Vaidya, I cannot treat emergencies.**\n"
            yield "Please visit the nearest hospital **immediately**.\n"
            return
        
        # 2. ALLOPATHY CHECK
        if any(word in user_message for word in ['tablet', 'capsule', 'antibiotic', 'english', 'allopathy']):
             yield "🙏 **A Note on Medicines**\n\n"
             yield "In Ayurveda, we treat the *root cause*, not just the symptoms. I do not prescribe chemical or allopathic medicines.\n\n"
             yield "However, I can suggest potent **Herbal Alternatives** that work with your body's natural healing intelligence.\n\n"

        # 3. DOSHA ANALYSIS (Simple inference)
        dosha_imbalance = self._analyze_dosha(user_message)
        
        # Search knowledge base
        found_data = None
        condition_name = ""
        
        for condition, data in self.knowledge_base.items():
            if re.search(condition, user_message):
                found_data = data
                condition_name = condition.split('|')[0].title()
                break
        
        # GENERATE DOCTOR RESPONSE
        response = ""
        
        if found_data:
            # Intro
            response += f"🙏 **Ayurvedic Diagnosis: {condition_name}**\n\n"
            if dosha_imbalance:
                response += f"It appears there is an aggravation of **{dosha_imbalance} Dosha** in your system.\n\n"
            else:
                response += "Let us bring your body back into balance with a natural regimen.\n\n"
            
            # 1. Aushadhi (Herbs)
            response += "🌿 **Aushadhi (Healing Herbs):**\n"
            for herb in found_data['herbs']:
                response += f"• **{herb}**: Known to restore balance.\n"
            response += "\n"
            
            # 2. Upashaya (Home Remedies)
            response += "🍵 **Upashaya (Home Remedies):**\n"
            for remedy in found_data['remedies'][:3]:
                response += f"• {remedy}\n"
            response += "\n"
            
            # 3. Pathya (Diet/Lifestyle)
            response += "🥗 **Pathya (Recommended Lifestyle):**\n"
            response += "• Eat warm, fresh, easy-to-digest meals.\n"
            response += "• " + self.general_tips[random.randint(0, len(self.general_tips)-1)] + "\n"
            
            # Outro
            response += "\n💡 *Vaidya's Note: Consistency is key in Ayurveda. Follow these for 3-5 days.*"
            
        else:
            # General Doctor Response
            response += "🙏 **I hear your concern.**\n\n"
            response += "While I don't have a specific protocol for this exact query right now, holistic healing starts with the basics.\n\n"
            response += "To strengthen your **Ojas (Vitality)** and immunity, I recommend:\n\n"
            response += "1. **Golden Milk**: Drink warm milk with turmeric before bed.\n"
            response += "2. **Digestive Fire (Agni)**: Sip warm water with cumin throughout the day.\n"
            response += "3. **Rest**: Sleep is the best healer.\n\n"
            response += "Could you describe your symptoms more specifically? (e.g., 'dry cough', 'burning sensation', 'joint pain')"

        # Stream the structured response
        for char in response:
            yield char
            await asyncio.sleep(0.005)

    def _analyze_dosha(self, text: str) -> str:
        """Infer potential Dosha imbalance from keywords"""
        pitta_keywords = ['burning', 'heat', 'redness', 'acidity', 'anger', 'inflammation', 'fever', 'rash']
        vata_keywords = ['pain', 'dry', 'gas', 'anxiety', 'insomnia', 'rough', 'cold', 'joint', 'worry']
        kapha_keywords = ['heavy', 'mucus', 'weight', 'sleepy', 'cold', 'cough', 'congestion', 'lazy']
        
        scores = {'Pitta (Fire)': 0, 'Vata (Air)': 0, 'Kapha (Earth)': 0}
        
        for word in text.split():
            if word in pitta_keywords: scores['Pitta (Fire)'] += 1
            if word in vata_keywords: scores['Vata (Air)'] += 1
            if word in kapha_keywords: scores['Kapha (Earth)'] += 1
            
        # Return the dominant dosha if score > 0
        best_dosha = max(scores, key=scores.get)
        if scores[best_dosha] > 0:
            return best_dosha
        return None
