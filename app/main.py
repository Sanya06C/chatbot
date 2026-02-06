"""
Flask Application Entry Point
Provides REST API endpoints for chatbot interaction
"""

from flask import Flask, request, jsonify
from typing import Dict, Any
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from .brain import chat_brain
from .config import settings, config_manager

# Initialize Flask app
app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False


@app.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint
    
    Returns:
        JSON response with status
    """
    return jsonify({
        "status": "healthy",
        "model": config_manager.get('model.name', 'gemini-pro')
    })


@app.route('/chat', methods=['POST'])
def chat():
    """
    Main chat endpoint
    
    Expected JSON body:
    {
        "message": "user message",
        "session_id": "optional_session_id",
        "include_history": true/false (optional)
    }
    
    Returns:
        JSON response with AI-generated answer
    """
    try:
        data = request.get_json()
        
        if not data or 'message' not in data:
            return jsonify({
                "success": False,
                "error": "Missing 'message' field in request body"
            }), 400
        
        message = data['message']
        session_id = data.get('session_id', 'default')
        include_history = data.get('include_history', True)
        
        # Generate response
        result = chat_brain.chat(
            message=message,
            session_id=session_id,
            include_history=include_history
        )
        
        if result.get('success'):
            return jsonify({
                "success": True,
                "response": result['response'],
                "session_id": session_id,
                "model": result.get('model'),
                "usage": {
                    "prompt_tokens": result.get('prompt_tokens', 0),
                    "completion_tokens": result.get('completion_tokens', 0)
                }
            })
        else:
            return jsonify({
                "success": False,
                "error": result.get('error', 'Unknown error'),
                "error_type": result.get('error_type')
            }), 500
            
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/config', methods=['POST'])
def update_config():
    """
    Update configuration at runtime
    
    Expected JSON body:
    {
        "system_prompt": "new system prompt text",
        "temperature": 0.8,
        "max_tokens": 1024
    }
    
    Returns:
        JSON response confirming update
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                "success": False,
                "error": "No configuration data provided"
            }), 400
        
        updated_fields = []
        
        # Update system prompt
        if 'system_prompt' in data:
            chat_brain.update_system_prompt(data['system_prompt'])
            updated_fields.append('system_prompt')
        
        # Update other config values
        for key in ['temperature', 'max_tokens']:
            if key in data:
                config_manager.set(f'model.{key}', data[key])
                updated_fields.append(key)
        
        return jsonify({
            "success": True,
            "updated_fields": updated_fields,
            "message": "Configuration updated successfully"
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/session/<session_id>', methods=['DELETE'])
def clear_session(session_id: str):
    """
    Clear a conversation session
    
    Args:
        session_id: Session ID to clear
    
    Returns:
        JSON response confirming deletion
    """
    try:
        chat_brain.clear_session(session_id)
        return jsonify({
            "success": True,
            "message": f"Session '{session_id}' cleared successfully"
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/sessions', methods=['GET'])
def list_sessions():
    """
    List all active sessions
    
    Returns:
        JSON response with session IDs
    """
    try:
        sessions = list(chat_brain.sessions.keys())
        return jsonify({
            "success": True,
            "sessions": sessions,
            "count": len(sessions)
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


def run_server():
    """
    Run the Flask development server
    """
    port = settings.flask_port
    debug = settings.flask_debug
    
    print(f"🚀 Starting Generic Chatbot API on port {port}")
    print(f"📝 Using model: {config_manager.get('model.name', 'gemini-pro')}")
    print(f"🔗 API Documentation: http://localhost:{port}")
    
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug
    )


if __name__ == '__main__':
    run_server()
