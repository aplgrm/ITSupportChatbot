import os
from typing import Dict, List

class Config:
    """Configuration management for the IT Support Chatbot"""
    
    def __init__(self):
        self.replicate_api_key = os.getenv('REPLICATE_API_KEY')
        self.replicate_base_url = os.getenv('REPLICATE_BASE_URL', 'https://api.replicate.com/v1')
        
        # Available models configuration (Replicate)
        self.available_models = {
            'o4-mini': {
                'name': 'openai/o4-mini',
                'provider': 'replicate',
                'max_tokens': 1000,
                'temperature': 0.7
            },
            'llama-70b': {
                'name': 'meta/meta-llama-3-70b-instruct',
                'provider': 'replicate',
                'max_tokens': 1000,
                'temperature': 0.7
            },
            'mixtral': {
                'name': 'mistralai/mixtral-8x7b-instruct-v0.1',
                'provider': 'replicate',
                'max_tokens': 1000,
                'temperature': 0.7
            }
        }
        
        self.default_model = os.getenv('DEFAULT_MODEL', 'o4-mini')
        
    def get_api_key(self) -> str:
        """Get the Replicate API key"""
        if not self.replicate_api_key:
            raise ValueError("REPLICATE_API_KEY environment variable is not set. Please check your .env file.")
        return self.replicate_api_key
    
    def get_available_models(self) -> Dict:
        """Get all available models configuration"""
        return self.available_models
    
    def get_default_model(self) -> str:
        """Get the default model name"""
        return self.default_model
    
    def get_model_config(self, model_key: str) -> Dict:
        """Get configuration for a specific model"""
        if model_key not in self.available_models:
            raise ValueError(f"Model '{model_key}' not found")
        return self.available_models[model_key]
