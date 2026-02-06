"""
Gemini Service Module
Wrapper around Google Generative AI SDK for API calls
"""

import google.generativeai as genai
from typing import Optional, Dict, Any, List
import time
from .config import settings, config_manager


class GeminiService:
    """
    Service class for interacting with Google Gemini API
    """
    
    def __init__(self):
        """
        Initialize the Gemini service with API key
        """
        genai.configure(api_key=settings.gemini_api_key)
        self.model_name = config_manager.get('model.name', settings.gemini_model)
        self.model = genai.GenerativeModel(self.model_name)
    
    def generate_response(
        self,
        prompt: str,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Generate a response from Gemini API
        
        Args:
            prompt: The input prompt/message
            temperature: Model temperature (0-1)
            max_tokens: Maximum tokens in response
            **kwargs: Additional generation parameters
        
        Returns:
            Dictionary containing response text and metadata
        
        Raises:
            Exception: If API call fails
        """
        try:
            # Get configuration values
            temp = temperature or config_manager.get('model.temperature', settings.temperature)
            max_tok = max_tokens or config_manager.get('model.max_tokens', settings.max_tokens)
            
            # Configure generation parameters
            generation_config = genai.types.GenerationConfig(
                temperature=temp,
                max_output_tokens=max_tok,
                top_p=config_manager.get('model.top_p', 0.9),
                top_k=config_manager.get('model.top_k', 40),
            )
            
            # Generate content
            response = self.model.generate_content(
                prompt,
                generation_config=generation_config
            )
            
            # Extract response text
            response_text = response.text if response.text else ""
            
            return {
                "success": True,
                "response": response_text,
                "model": self.model_name,
                "prompt_tokens": response.usage_metadata.prompt_token_count if hasattr(response, 'usage_metadata') else 0,
                "completion_tokens": response.usage_metadata.candidates_token_count if hasattr(response, 'usage_metadata') else 0,
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "error_type": type(e).__name__
            }
    
    def generate_streaming_response(self, prompt: str, **kwargs):
        """
        Generate a streaming response from Gemini API
        
        Args:
            prompt: The input prompt/message
            **kwargs: Additional generation parameters
        
        Yields:
            Response chunks as they are generated
        """
        try:
            temp = kwargs.get('temperature') or config_manager.get('model.temperature', settings.temperature)
            
            generation_config = genai.types.GenerationConfig(
                temperature=temp,
                max_output_tokens=config_manager.get('model.max_tokens', settings.max_tokens),
            )
            
            response = self.model.generate_content(
                prompt,
                generation_config=generation_config,
                stream=True
            )
            
            for chunk in response:
                if chunk.text:
                    yield chunk.text
                    
        except Exception as e:
            yield f"Error: {str(e)}"


# Global service instance
gemini_service = GeminiService()
