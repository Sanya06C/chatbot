"""
Verify Available Gemini Models
Lists all available models from the Gemini API
"""

import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment
load_dotenv()

# Configure API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

print("=" * 70)
print("Available Gemini Models:")
print("=" * 70)

for m in genai.list_models():
    print(f"  • {m.name}")

print("\n" + "=" * 70)
print("Testing models/gemini-1.5-flash:")
print("=" * 70)

# Test the model
model = genai.GenerativeModel("models/gemini-1.5-flash")
resp = model.generate_content("Say hello in a friendly way!")
print(f"\nResponse: {resp.text}")
print("\n✅ Model test successful!")
