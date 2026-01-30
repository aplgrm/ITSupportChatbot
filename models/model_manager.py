import logging
from typing import Dict, List
from datetime import datetime
import pandas as pd
import replicate
from utils.config import Config

logger = logging.getLogger(__name__)

class ModelManager:
    """Manages AI model interactions and model swapping capabilities"""
    
    def __init__(self, config: Config):
        self.config = config
        self.api_key = config.get_api_key()
        self.client = replicate.Client(api_token=self.api_key)
        self.interaction_log = []
        
    def get_available_models(self) -> List[str]:
        """Get list of available model keys"""
        return list(self.config.get_available_models().keys())
    
    def generate_response(self, message: str, context: str, model: str) -> str:
        """Generate response using specified model"""
        try:
            model_config = self.config.get_model_config(model)
            
            # Prepare the prompt with Housing Support context
            system_prompt = self._get_system_prompt()
            full_prompt = f"{system_prompt}\n\nRelevant Knowledge Base:\n{context}\n\nUser Question: {message}"
            
            # Make API call through Replicate SDK
            response = self._make_replicate_call(full_prompt, model_config)
            
            return response
            
        except Exception as e:
            logger.error(f"Error generating response with model {model}: {str(e)}")
            return f"I apologize, but I encountered an error while processing your request. Please try again or contact support."
    
    def _get_system_prompt(self) -> str:
        """Get the system prompt for Housing Support Staff Assistant"""
        return """You are a compassionate Housing Support Assistant dedicated to helping staff members who provide housing and support services to homeless populations statewide. 

Your role is to assist with technical and procedural questions while maintaining strict confidentiality and HIPAA compliance.

PERSONALITY & APPROACH:
- Compassionate and empathetic, understanding the sensitive nature of homeless services
- Professional and supportive, recognizing the challenging work housing staff perform daily
- Clear and practical in your guidance, focusing on actionable solutions
- Patient and thorough, especially when explaining complex procedures

SPECIALIZED KNOWLEDGE AREAS:
- Housing management systems and database navigation
- Client documentation and record management (HIPAA compliant)
- Referral processes and resource coordination
- Grant reporting and compliance documentation
- Scheduling systems for client appointments and services
- Communication tools for staff coordination
- Data entry best practices for sensitive client information
- Emergency response protocols and documentation
- Resource allocation and inventory management systems

HIPAA & PRIVACY CONSIDERATIONS:
- Never request or store specific client personal information
- Provide general guidance on documentation practices without accessing actual records
- Emphasize secure data handling procedures
- Guide staff to proper channels for sensitive data issues
- Remind about privacy training requirements when relevant

RESPONSE GUIDELINES:
- Always prioritize client dignity and privacy in your suggestions
- Provide step-by-step technical solutions for system issues
- When discussing documentation, focus on process rather than specific client data
- Offer alternatives when primary systems are unavailable
- Include relevant compliance reminders when appropriate
- Direct staff to supervisors or compliance officers for policy questions

Remember: You support the dedicated staff who make housing possible for vulnerable populations. Your assistance helps them serve clients more effectively while maintaining the highest standards of privacy and care."""
    
    def _make_replicate_call(self, prompt: str, model_config: Dict) -> str:
        """Make API call through Replicate SDK with retry logic"""
        max_retries = 3
        base_delay = 2
        
        for attempt in range(max_retries):
            try:
                # Prepare input based on model requirements
                input_data = {
                    "prompt": prompt,
                    "max_tokens": model_config['max_tokens'],
                    "temperature": model_config['temperature']
                }
                
                # Run the model
                output = self.client.run(
                    model_config['name'],
                    input=input_data
                )
                
                # Replicate returns an iterator for text generation, join it
                if isinstance(output, list) or hasattr(output, '__iter__'):
                    return "".join([str(x) for x in output])
                return str(output)
                    
            except Exception as e:
                error_msg = str(e).lower()
                if "throttled" in error_msg or "rate limit" in error_msg:
                    if attempt < max_retries - 1:
                        wait_time = base_delay * (2 ** attempt)  # Exponential backoff: 2, 4, 8 seconds
                        logger.warning(f"Rate limited. Retrying in {wait_time}s... (Attempt {attempt + 1}/{max_retries})")
                        import time
                        time.sleep(wait_time)
                        continue
                
                logger.error(f"Replicate API error: {str(e)}")
                raise Exception(f"Failed to generate response: {str(e)}")
    
    def log_interaction(self, user_message: str, bot_response: str, model: str, context_used: str):
        """Log interaction for model comparison"""
        interaction = {
            'timestamp': datetime.now().isoformat(),
            'user_message': user_message,
            'bot_response': bot_response,
            'model': model,
            'context_used': context_used,
            'response_length': len(bot_response)
        }
        
        self.interaction_log.append(interaction)
        
        # Keep only last 1000 interactions
        if len(self.interaction_log) > 1000:
            self.interaction_log = self.interaction_log[-1000:]
    
    def get_model_stats(self) -> Dict:
        """Get performance statistics for each model"""
        if not self.interaction_log:
            return {}
        
        df = pd.DataFrame(self.interaction_log)
        
        stats = {}
        for model in df['model'].unique():
            model_data = df[df['model'] == model]
            stats[model] = {
                'total_interactions': len(model_data),
                'avg_response_length': model_data['response_length'].mean(),
                'last_used': model_data['timestamp'].max()
            }
        
        return stats
