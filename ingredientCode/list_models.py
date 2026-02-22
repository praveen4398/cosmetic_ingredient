"""
Script to list available Gemini models
"""
import google.generativeai as genai

# Configure API
GEMINI_API_KEY = 'AIzaSyA42k-BenBhgrmQeEjLfyPP8vToblv6QJI'
genai.configure(api_key=GEMINI_API_KEY)

print("\n" + "="*60)
print("AVAILABLE GEMINI MODELS")
print("="*60 + "\n")

try:
    for model in genai.list_models():
        if 'generateContent' in model.supported_generation_methods:
            print(f"✅ Model: {model.name}")
            print(f"   Display Name: {model.display_name}")
            print(f"   Description: {model.description}")
            print(f"   Supported methods: {model.supported_generation_methods}")
            print("-" * 60)
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "="*60)
