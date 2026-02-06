"""
Configuration Module
Handles loading environment variables and YAML configuration files
"""

import os
import yaml
from pathlib import Path
from pydantic_settings import BaseSettings
from pydantic import Field
from typing import Optional, Dict, Any


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables
    """
    # API Configuration
    gemini_api_key: str = Field(alias="GEMINI_API_KEY")
    
    # Flask Configuration
    flask_env: str = Field(default="development", alias="FLASK_ENV")
    flask_debug: bool = Field(default=True, alias="FLASK_DEBUG")
    flask_port: int = Field(default=5000, alias="FLASK_PORT")
    
    # Model Configuration
    gemini_model: str = Field(default="gemini-pro", alias="GEMINI_MODEL")
    max_tokens: int = Field(default=2048, alias="MAX_TOKENS")
    temperature: float = Field(default=0.7, alias="TEMPERATURE")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


class ConfigManager:
    """
    Manages YAML configuration and runtime updates
    """
    
    def __init__(self, config_path: str = "config.yaml"):
        """
        Initialize the configuration manager
        
        Args:
            config_path: Path to the YAML configuration file
        """
        self.config_path = Path(config_path)
        self.config_data = self._load_yaml()
        self.runtime_overrides: Dict[str, Any] = {}
    
    def _load_yaml(self) -> Dict[str, Any]:
        """
        Load configuration from YAML file
        
        Returns:
            Dictionary containing configuration data
        """
        if not self.config_path.exists():
            return {}
        
        with open(self.config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f) or {}
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get a configuration value
        
        Args:
            key: Configuration key (supports dot notation, e.g., 'model.name')
            default: Default value if key not found
        
        Returns:
            Configuration value
        """
        # Check runtime overrides first
        if key in self.runtime_overrides:
            return self.runtime_overrides[key]
        
        # Navigate through nested keys
        keys = key.split('.')
        value = self.config_data
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def set(self, key: str, value: Any):
        """
        Set a runtime configuration override
        
        Args:
            key: Configuration key
            value: New value
        """
        self.runtime_overrides[key] = value
    
    def reload(self):
        """
        Reload configuration from YAML file
        """
        self.config_data = self._load_yaml()


# Global instances
settings = Settings()
config_manager = ConfigManager()
