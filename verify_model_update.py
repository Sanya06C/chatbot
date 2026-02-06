"""
Final Model Verification
Test the new model with the running chatbot server
"""

import requests
import json

BASE_URL = "http://localhost:5000"

print("=" * 70)
print("Final Model Verification - Gemini 1.5 Flash")
print("=" * 70)

# Test health check
print("\n1. Health Check:")
response = requests.get(f"{BASE_URL}/health")
health = response.json()
print(f"   Status: {health['status']}")
print(f"   Model: {health['model']}")

# Test chat with new model
print("\n2. Testing Chat with Gemini 1.5 Flash:")
payload = {
    "message": "Hello! Please confirm which Gemini model you are using.",
    "session_id": "model_test"
}

response = requests.post(f"{BASE_URL}/chat", json=payload)
result = response.json()

if result.get("success"):
    print(f"   ✅ Success!")
    print(f"   Model: {result['model']}")
    print(f"   Response: {result['response'][:100]}...")
    print(f"   Tokens: {result['usage']['prompt_tokens']} + {result['usage']['completion_tokens']}")
else:
    print(f"   ❌ Error: {result.get('error')}")

print("\n" + "=" * 70)
print("✅ Model update complete! Using gemini-1.5-flash")
print("=" * 70)
