"""
Test script to verify Gemini API is working correctly
"""
import requests
import json

# Configure API
GEMINI_API_KEY = 'AIzaSyA42k-BenBhgrmQeEjLfyPP8vToblv6QJI'

def test_ingredient_search(ingredient_name):
    """Test searching for an ingredient and getting side effects"""
    try:
        prompt = f"Provide a concise summary of potential side effects for the cosmetic ingredient {ingredient_name} in 2-3 sentences. Focus on medical information and negative effects."
        
        print(f"\n{'='*60}")
        print(f"Testing ingredient: {ingredient_name}")
        print(f"{'='*60}")
        print(f"\nPrompt: {prompt}\n")
        print("Calling Gemini API via REST...")
        
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-exp:generateContent?key={GEMINI_API_KEY}"
        
        payload = {
            "contents": [{
                "parts": [{"text": prompt}]
            }]
        }
        
        headers = {'Content-Type': 'application/json'}
        response = requests.post(url, json=payload, headers=headers)
        
        if response.status_code == 200:
            result = response.json()
            text = result['candidates'][0]['content']['parts'][0]['text']
            
            print(f"\n✅ SUCCESS! Response received:")
            print(f"\n{text}")
            print(f"\n{'='*60}\n")
            return True
        else:
            print(f"\n❌ ERROR: API returned status {response.status_code}")
            print(f"Response: {response.text}")
            print(f"\n{'='*60}\n")
            return False
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        print(f"\n{'='*60}\n")
        return False

if __name__ == "__main__":
    print("\n" + "="*60)
    print("GEMINI API TEST SCRIPT")
    print("="*60)
    
    # Test with common cosmetic ingredients
    test_ingredients = [
        "Phenoxyethanol",
        "Parabens",
        "Retinol"
    ]
    
    success_count = 0
    for ingredient in test_ingredients:
        if test_ingredient_search(ingredient):
            success_count += 1
    
    print("\n" + "="*60)
    print(f"RESULTS: {success_count}/{len(test_ingredients)} tests passed")
    print("="*60)
    
    if success_count == len(test_ingredients):
        print("\n✅ All tests passed! Gemini API is working correctly.")
        print("You can now use the ingredient search feature in the app.")
    else:
        print("\n⚠️ Some tests failed. Please check your API key and internet connection.")
