"""
Quick Test - Single API Call
Tests the chatbot with a simple request
"""

import requests
import json

BASE_URL = "http://localhost:5000"

# Test 1: Health Check
print("=" * 60)
print("TEST 1: Health Check")
print("=" * 60)
response = requests.get(f"{BASE_URL}/health")
print(json.dumps(response.json(), indent=2))

# Test 2: Simple Chat
print("\n" + "=" * 60)
print("TEST 2: Simple Chat")
print("=" * 60)
print("User: Hello! What can you help me with?")

payload = {
    "message": "Hello! What can you help me with?",
    "session_id": "quick_test"
}

response = requests.post(
    f"{BASE_URL}/chat",
    headers={"Content-Type": "application/json"},
    json=payload
)

result = response.json()
if result.get("success"):
    print(f"\n🤖 Bot: {result['response']}")
    print(f"\n📊 Tokens: {result['usage']['prompt_tokens']} prompt + {result['usage']['completion_tokens']} completion")
else:
    print(f"Error: {result.get('error')}")

# Test 3: Follow-up Question
print("\n" + "=" * 60)
print("TEST 3: Follow-up with Memory")
print("=" * 60)
print("User: Can you explain REST APIs in one sentence?")

payload = {
    "message": "Can you explain REST APIs in one sentence?",
    "session_id": "quick_test"
}

response = requests.post(f"{BASE_URL}/chat", json=payload)
result = response.json()

if result.get("success"):
    print(f"\n🤖 Bot: {result['response']}")
else:
    print(f"Error: {result.get('error')}")

# Test 4: Pirate Mode
print("\n" + "=" * 60)
print("TEST 4: Dynamic Prompt Change (Pirate Mode)")
print("=" * 60)

# Update to pirate mode
config_payload = {
    "system_prompt": "You are a friendly pirate assistant. Always speak like a pirate using 'Ahoy!', 'matey', 'arr', etc."
}
requests.post(f"{BASE_URL}/config", json=config_payload)
print("Updated system prompt to Pirate Mode")

# Clear session for fresh start
requests.delete(f"{BASE_URL}/session/pirate_test")

print("\nUser: Hello! Who are you?")
payload = {
    "message": "Hello! Who are you?",
    "session_id": "pirate_test"
}

response = requests.post(f"{BASE_URL}/chat", json=payload)
result = response.json()

if result.get("success"):
    print(f"\n🏴‍☠️ Pirate Bot: {result['response']}")
else:
    print(f"Error: {result.get('error')}")

print("\n" + "=" * 60)
print("✅ All tests completed!")
print("=" * 60)
