# ============================================================
#   utils/llm_helper.py
#   Groq API helper for:
#   1. Crop Disease Detection (image → base64 → Groq)
#   2. Smart Farming Chatbot (conversation → Groq)
# ============================================================

import os
import base64
import json
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Groq models
MODEL = "meta-llama/llama-4-scout-17b-16e-instruct"   # Vision model
CHAT_MODEL = "llama-3.3-70b-versatile"                # Chat model


# ============================================================
# Crop Disease Detection
# ============================================================

def detect_crop_disease(image_bytes: bytes, language: str = "English") -> dict:
    """
    Detect crop disease using Groq Vision model.

    Args:
        image_bytes : raw image bytes
        language    : response language

    Returns:
        dict containing disease details
    """

    try:

        # Convert image to base64
        image_base64 = base64.b64encode(image_bytes).decode("utf-8")

        prompt = f"""
You are an expert agricultural AI assistant.

Analyze this crop leaf image carefully and detect any disease.

IMPORTANT:
- Respond completely in {language}.
- Do NOT switch language.

Return ONLY valid JSON with NO markdown or backticks.

Format:
{{
  "crop": "crop name",
  "disease": "disease name or Healthy",
  "confidence": "High or Medium or Low",
  "severity": "Mild or Moderate or Severe or None",
  "symptoms": ["symptom 1", "symptom 2", "symptom 3"],
  "treatment": ["step 1", "step 2", "step 3"],
  "prevention": ["tip 1", "tip 2"],
  "organic_remedy": "describe natural remedy"
}}
"""

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{image_base64}"
                            }
                        },
                        {
                            "type": "text",
                            "text": prompt
                        }
                    ]
                }
            ],
            max_tokens=1024,
            temperature=0.3
        )

        result_text = response.choices[0].message.content.strip()

        # Clean JSON formatting if model adds markdown
        result_text = result_text.replace("```json", "").replace("```", "").strip()

        return json.loads(result_text)

    except Exception as e:
        return {
            "crop": "Unknown",
            "disease": "Error",
            "confidence": "Low",
            "severity": "Unknown",
            "symptoms": [],
            "treatment": [f"AI service error: {str(e)}"],
            "prevention": [],
            "organic_remedy": ""
        }


# ============================================================
# Smart Farming Chatbot
# ============================================================

def farming_chat(messages: list, language: str = "English") -> str:
    """
    Farming chatbot powered by Groq LLM.

    Args:
        messages : chat history
        language : response language

    Returns:
        AI reply
    """

    try:

        system_prompt = f"""
You are **Raithu Bidda AI**, an expert agricultural assistant for Indian farmers.

IMPORTANT RULES:
- ALWAYS respond in {language}.
- Do NOT switch languages.
- Use simple farmer-friendly language.

Your expertise includes:

🌾 Crop cultivation
🌱 Soil health and fertilizers
💧 Irrigation methods (drip, sprinkler)
🐛 Pest and disease management
🌿 Organic farming techniques
🏛 Government schemes (PM-KISAN, Fasal Bima Yojana, Kisan Credit Card)
📈 Market prices and crop selling tips

Response Style:
- Short and clear answers
- Use bullet points when helpful
- Use emojis for clarity
- Maximum 200 words
"""

        full_messages = [{"role": "system", "content": system_prompt}] + messages

        response = client.chat.completions.create(
            model=CHAT_MODEL,
            messages=full_messages,
            max_tokens=1024,
            temperature=0.5
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"⚠️ AI service error: {str(e)}"