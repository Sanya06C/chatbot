"""
Brain Module
Manages conversation context, history, and prompt assembly
"""

from typing import List, Dict, Any, Optional
from datetime import datetime
from .config import config_manager
from .service import gemini_service


class Message:
    """
    Represents a single message in conversation history
    """
    
    def __init__(self, role: str, content: str, timestamp: Optional[datetime] = None):
        """
        Initialize a message
        
        Args:
            role: Either 'user' or 'assistant'
            content: Message content
            timestamp: Message timestamp
        """
        self.role = role
        self.content = content
        self.timestamp = timestamp or datetime.now()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert message to dictionary"""
        return {
            "role": self.role,
            "content": self.content,
            "timestamp": self.timestamp.isoformat()
        }


class ConversationSession:
    """
    Manages a single conversation session with history
    """
    
    def __init__(self, session_id: str):
        """
        Initialize a conversation session
        
        Args:
            session_id: Unique session identifier
        """
        self.session_id = session_id
        self.history: List[Message] = []
        self.context_data: Dict[str, Any] = {}
        self.max_history = config_manager.get('conversation.max_history', 10)
    
    def add_message(self, role: str, content: str):
        """
        Add a message to conversation history
        
        Args:
            role: Message role ('user' or 'assistant')
            content: Message content
        """
        message = Message(role, content)
        self.history.append(message)
        
        # Trim history if exceeds max
        if len(self.history) > self.max_history * 2:  # *2 for user+assistant pairs
            self.history = self.history[-(self.max_history * 2):]
    
    def get_history_text(self) -> str:
        """
        Get formatted conversation history as text
        
        Returns:
            Formatted history string
        """
        history_lines = []
        for msg in self.history:
            role_label = "User" if msg.role == "user" else "Assistant"
            history_lines.append(f"{role_label}: {msg.content}")
        
        return "\n".join(history_lines)
    
    def set_context(self, key: str, value: Any):
        """
        Set context data for this session
        
        Args:
            key: Context key
            value: Context value
        """
        self.context_data[key] = value
    
    def clear_history(self):
        """Clear conversation history"""
        self.history = []


class ChatBrain:
    """
    Main brain orchestrating prompts, context, and responses
    """
    
    def __init__(self):
        """Initialize the chat brain"""
        self.sessions: Dict[str, ConversationSession] = {}
        self.system_prompt = config_manager.get('system_prompt', '')
    
    def get_session(self, session_id: str) -> ConversationSession:
        """
        Get or create a conversation session
        
        Args:
            session_id: Session identifier
        
        Returns:
            ConversationSession instance
        """
        if session_id not in self.sessions:
            self.sessions[session_id] = ConversationSession(session_id)
        return self.sessions[session_id]
    
    def build_prompt(
        self,
        user_message: str,
        session_id: str,
        include_history: bool = True,
        custom_system_prompt: Optional[str] = None
    ) -> str:
        """
        Build the complete prompt for Gemini API
        
        Args:
            user_message: Current user message
            session_id: Session ID for history retrieval
            include_history: Whether to include conversation history
            custom_system_prompt: Override default system prompt
        
        Returns:
            Complete assembled prompt
        """
        session = self.get_session(session_id)
        
        # Start with system prompt
        system = custom_system_prompt or self.system_prompt
        prompt_parts = []
        
        if system:
            prompt_parts.append(f"SYSTEM INSTRUCTIONS:\n{system}\n")
        
        # Add conversation history if enabled
        if include_history and session.history:
            history_text = session.get_history_text()
            prompt_parts.append(f"CONVERSATION HISTORY:\n{history_text}\n")
        
        # Add current user message
        prompt_parts.append(f"User: {user_message}")
        
        return "\n".join(prompt_parts)
    
    def chat(
        self,
        message: str,
        session_id: str = "default",
        include_history: bool = True,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Process a chat message and generate response
        
        Args:
            message: User message
            session_id: Session identifier
            include_history: Whether to use conversation history
            **kwargs: Additional parameters for generation
        
        Returns:
            Response dictionary
        """
        session = self.get_session(session_id)
        
        # Build complete prompt
        full_prompt = self.build_prompt(
            user_message=message,
            session_id=session_id,
            include_history=include_history
        )
        
        # Generate response
        result = gemini_service.generate_response(full_prompt, **kwargs)
        
        # Update history if successful
        if result.get('success'):
            session.add_message('user', message)
            session.add_message('assistant', result['response'])
        
        return result
    
    def update_system_prompt(self, new_prompt: str):
        """
        Update the global system prompt
        
        Args:
            new_prompt: New system prompt text
        """
        self.system_prompt = new_prompt
        config_manager.set('system_prompt', new_prompt)
    
    def clear_session(self, session_id: str):
        """
        Clear a specific session
        
        Args:
            session_id: Session to clear
        """
        if session_id in self.sessions:
            del self.sessions[session_id]


# Global brain instance
chat_brain = ChatBrain()
