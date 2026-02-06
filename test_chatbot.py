"""
Test Script for Generic Chatbot
Demonstrates basic chatbot functionality with sample prompts
"""

import requests
import json
import time

# Configuration
BASE_URL = "http://localhost:5000"
SESSION_ID = "test_session_001"

def print_separator():
    print("\n" + "="*70 + "\n")

def test_health_check():
    """Test the health check endpoint"""
    print("🏥 Testing Health Check...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print_separator()

def test_chat(message: str, session_id: str = SESSION_ID):
    """Test the chat endpoint with a message"""
    print(f"💬 User: {message}")
    
    payload = {
        "message": message,
        "session_id": session_id,
        "include_history": True
    }
    
    response = requests.post(
        f"{BASE_URL}/chat",
        headers={"Content-Type": "application/json"},
        json=payload
    )
    
    result = response.json()
    
    if result.get("success"):
        print(f"🤖 Assistant: {result['response']}")
        print(f"\n📊 Token Usage: {result['usage']['prompt_tokens']} prompt + {result['usage']['completion_tokens']} completion")
    else:
        print(f"❌ Error: {result.get('error')}")
    
    print_separator()
    return result

def test_config_update():
    """Test updating the system prompt"""
    print("⚙️ Updating System Prompt to Pirate Mode...")
    
    payload = {
        "system_prompt": "You are a friendly pirate assistant. You always speak like a pirate, using phrases like 'Ahoy!', 'matey', 'arr', and other pirate slang. You're helpful but always maintain your pirate personality!"
    }
    
    response = requests.post(
        f"{BASE_URL}/config",
        headers={"Content-Type": "application/json"},
        json=payload
    )
    
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print_separator()

def test_session_clear():
    """Test clearing a session"""
    print(f"🗑️ Clearing session: {SESSION_ID}")
    
    response = requests.delete(f"{BASE_URL}/session/{SESSION_ID}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print_separator()

def run_sample_conversation():
    """Run a sample conversation demonstrating the chatbot"""
    
    print("🎉 GENERIC CHATBOT TEST SCRIPT")
    print("="*70)
    print("\nMake sure the server is running (python run.py)")
    print("Press Ctrl+C to stop at any time\n")
    
    try:
        # Test 1: Health Check
        test_health_check()
        time.sleep(1)
        
        # Test 2: Basic Conversation
        print("📝 TEST 1: Basic Conversation")
        print("-" * 70)
        test_chat("Hello! What can you help me with?")
        time.sleep(1)
        
        test_chat("Can you explain what a REST API is in simple terms?")
        time.sleep(1)
        
        test_chat("That's helpful! Can you give me an example?")
        time.sleep(1)
        
        # Test 3: Update Configuration (Pirate Mode!)
        print("\n📝 TEST 2: Dynamic Prompt Update (Pirate Mode)")
        print("-" * 70)
        test_config_update()
        time.sleep(1)
        
        # Clear session for fresh start
        test_session_clear()
        time.sleep(1)
        
        # Test with new personality
        test_chat("Hello! Who are you?", session_id="pirate_session")
        time.sleep(1)
        
        test_chat("Tell me about Python programming", session_id="pirate_session")
        time.sleep(1)
        
        # Test 4: Multi-turn conversation with history
        print("\n📝 TEST 3: Multi-turn Conversation with Memory")
        print("-" * 70)
        
        # Reset to normal mode
        requests.post(
            f"{BASE_URL}/config",
            json={"system_prompt": "You are a helpful AI assistant."}
        )
        
        test_chat("My name is Alex and I'm learning Python", session_id="memory_test")
        time.sleep(1)
        
        test_chat("What's my name?", session_id="memory_test")
        time.sleep(1)
        
        test_chat("What am I learning?", session_id="memory_test")
        time.sleep(1)
        
        print("\n✅ All tests completed successfully!")
        print("\n💡 TIP: The chatbot maintains conversation history per session_id")
        print("💡 TIP: You can update the system prompt anytime via /config endpoint")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Cannot connect to server!")
        print("Please start the server first: python run.py")
    except KeyboardInterrupt:
        print("\n\n⚠️ Tests interrupted by user")
    except Exception as e:
        print(f"\n❌ Error occurred: {str(e)}")

if __name__ == "__main__":
    run_sample_conversation()
