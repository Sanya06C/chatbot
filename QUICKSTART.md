# Quick Start Guide

## 🚀 Your Chatbot is READY!

### ✅ What's Been Set Up

1. **API Key Configured**: Your Gemini API key is in `.env`
2. **Code Activated**: All Python modules are uncommented and working
3. **Dependencies Installed**: All required packages installed
4. **Server Running**: Flask server on port 5000

### 🎯 How to Use

#### Option 1: Start the Server (if not running)
```bash
python run.py
```

#### Option 2: Interactive Chat (Recommended!)
Open a NEW terminal and run:
```bash
python chat_client.py
```

Commands available:
- Type messages to chat
- `/pirate` - Switch to pirate mode
- `/normal` - Switch to normal mode
- `/clear` - Clear conversation history
- `/quit` - Exit

#### Option 3: Run Automated Tests
```bash
python quick_test.py
```
This tests:
- Health check
- Basic conversation
- Conversation memory
- Dynamic prompt switching (pirate mode!)

#### Option 4: Full Test Suite
```bash
python test_chatbot.py
```

### 📡 API Endpoints

Your chatbot is running at `http://localhost:5000`

- `GET /health` - Check if server is running
- `POST /chat` - Send messages
- `POST /config` - Update prompts dynamically
- `DELETE /session/<id>` - Clear session
- `GET /sessions` - List active sessions

### 💡 Sample API Request

```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d "{\"message\": \"Hello!\"}"
```

### 🎨 Custom Prompts

Update the chatbot persona anytime:

```python
import requests
requests.post("http://localhost:5000/config", json={
    "system_prompt": "You are a [your custom persona here]..."
})
```

### 📁 Project Files

- `app/config.py` - Configuration management
- `app/service.py` - Gemini API wrapper
- `app/brain.py` - Conversation logic
- `app/main.py` - Flask API
- `chat_client.py` - Interactive CLI ⭐
- `quick_test.py` - Quick test script ⭐
- `test_chatbot.py` - Full test suite

---

**🎉 READY FOR HACKATHON!**

When you get your problem statement:
1. Update `config.yaml` with domain-specific prompts
2. Or use `/config` endpoint to change prompts on-the-fly
3. Add any domain data via `session.set_context()`
4. Deploy and demo!
