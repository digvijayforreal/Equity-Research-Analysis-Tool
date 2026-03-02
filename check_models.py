import google.generativeai as genai

# Replace with your API key
API_KEY = "api key here"

genai.configure(api_key=API_KEY)

print("Available models:")
for model in genai.list_models():
    if 'generateContent' in model.supported_generation_methods:
        print(f"- {model.name}")
