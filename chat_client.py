"""
Simple Interactive Chat Client
A simple command-line interface to interact with the chatbot
"""

import requests
import json
import sys

BASE_URL = "http://localhost:5000"

def chat_loop():
    """Interactive chat loop"""
    print("🤖 Generic Chatbot - Interactive Mode")
    print("=" * 60)
    print("Type your messages and press Enter to chat")
    print("Commands:")
    print("  /quit - Exit the chat")
    print("  /clear - Clear conversation history")
    print("  /pirate - Switch to pirate mode")
    print("  /normal - Switch to normal mode")
    print("=" * 60)
    print()
    
    session_id = "interactive_session"
    
    try:
        # Test connection
        requests.get(f"{BASE_URL}/health", timeout=2)
    except:
        print("❌ Error: Cannot connect to chatbot server!")
        print("Please start the server first: python run.py")
        return
    
    print("✅ Connected to chatbot server\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            # Handle commands
            if user_input.lower() == '/quit':
                print("\n👋 Goodbye!")
                break
            
            elif user_input.lower() == '/clear':
                response = requests.delete(f"{BASE_URL}/session/{session_id}")
                print("🗑️ Conversation history cleared\n")
                continue
            
            elif user_input.lower() == '/pirate':
                payload = {
                    "system_prompt": "You are a friendly pirate assistant. Speak like a pirate using 'Ahoy!', 'matey', 'arr', etc."
                }
                requests.post(f"{BASE_URL}/config", json=payload)
                print("🏴‍☠️ Switched to Pirate Mode!\n")
                continue
            
            elif user_input.lower() == '/normal':
                payload = {
                    "system_prompt": "You are a helpful AI assistant. You provide clear, accurate, and concise responses."
                }
                requests.post(f"{BASE_URL}/config", json=payload)
                print("🤖 Switched to Normal Mode\n")
                continue
            
            # Send chat message
            payload = {
                "message": user_input,
                "session_id": session_id,
                "include_history": True
            }
            
            response = requests.post(
                f"{BASE_URL}/chat",
                headers={"Content-Type": "application/json"},
                json=payload,
                timeout=30
            )
            
            result = response.json()
            
            if result.get("success"):
                print(f"\n🤖 Bot: {result['response']}\n")
            else:
                print(f"\n❌ Error: {result.get('error')}\n")
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except requests.exceptions.Timeout:
            print("\n⏱️ Request timed out. Try again.\n")
        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")

if __name__ == "__main__":
    chat_loop()
