"""
Check available models for your API key
"""
import google.generativeai as genai

# Configure API
GEMINI_API_KEY = 'AIzaSyA42k-BenBhgrmQeEjLfyPP8vToblv6QJI'
genai.configure(api_key=GEMINI_API_KEY)

print("\n" + "="*70)
print("CHECKING AVAILABLE GEMINI MODELS")
print("="*70 + "\n")

try:
    models = genai.list_models()
    
    print("Models that support generateContent:\n")
    
    for m in models:
        if 'generateContent' in m.supported_generation_methods:
            print(f"✅ Model Name: {m.name}")
            print(f"   Display: {m.display_name}")
            print(f"   Methods: {', '.join(m.supported_generation_methods)}")
            print("-" * 70)
    
    print("\n" + "="*70)
    print("Use one of the model names above in your code")
    print("="*70 + "\n")
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("\nTrying alternative approach...\n")
    
    # Try common model names
    test_models = [
        'gemini-pro',
        'models/gemini-pro',
        'gemini-1.5-flash',
        'models/gemini-1.5-flash',
        'gemini-1.0-pro',
        'models/gemini-1.0-pro'
    ]
    
    print("Testing common model names:\n")
    for model_name in test_models:
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content("Say hello")
            print(f"✅ WORKS: {model_name}")
        except Exception as e:
            print(f"❌ FAILS: {model_name} - {str(e)[:50]}...")
