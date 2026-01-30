from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
import os
from dotenv import load_dotenv
import logging
from datetime import datetime

# Import our custom modules
from models.model_manager import ModelManager
from knowledge.housing_support_knowledge_base import HousingSupportKnowledgeBase
from utils.config import Config

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret-key')
CORS(app)

# Configure logging
logging.basicConfig(
    level=getattr(logging, os.getenv('LOG_LEVEL', 'INFO')),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize components
config = Config()
model_manager = ModelManager(config)
knowledge_base = HousingSupportKnowledgeBase()

@app.route('/')
def index():
    """Render the main chat interface"""
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat requests"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        selected_model = data.get('model', config.get_default_model())
        
        if not user_message:
            return jsonify({'error': 'Message cannot be empty'}), 400
        
        # Get relevant IT knowledge
        context = knowledge_base.get_relevant_context(user_message)
        
        # Generate response using selected model
        response = model_manager.generate_response(
            message=user_message,
            context=context,
            model=selected_model
        )
        
        # Log the interaction for model comparison
        model_manager.log_interaction(
            user_message=user_message,
            bot_response=response,
            model=selected_model,
            context_used=context
        )
        
        return jsonify({
            'response': response,
            'model': selected_model,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/models', methods=['GET'])
def get_models():
    """Get list of available models"""
    try:
        models = model_manager.get_available_models()
        return jsonify({'models': models})
    except Exception as e:
        logger.error(f"Error getting models: {str(e)}")
        return jsonify({'error': 'Failed to get models'}), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get model performance statistics"""
    try:
        stats = model_manager.get_model_stats()
        return jsonify({'stats': stats})
    except Exception as e:
        logger.error(f"Error getting stats: {str(e)}")
        return jsonify({'error': 'Failed to get statistics'}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """API health check endpoint for monitoring and diagnostics"""
    try:
        # Check database connectivity (knowledge base)
        kb_status = "operational"
        try:
            knowledge_base.get_relevant_context("test")
        except Exception as e:
            kb_status = f"error: {str(e)}"
        
        # Check model manager status
        model_status = "operational"
        available_models = []
        try:
            available_models = model_manager.get_available_models()
        except Exception as e:
            model_status = f"error: {str(e)}"
        
        # Check API key configuration
        api_status = "configured"
        try:
            config.get_api_key()
        except Exception as e:
            api_status = f"error: {str(e)}"
        
        # System status
        health_data = {
            "status": "healthy",
            "timestamp": datetime.now().isoformat(),
            "version": "1.0.0",
            "components": {
                "knowledge_base": kb_status,
                "model_manager": model_status,
                "api_configuration": api_status
            },
            "available_models": available_models,
            "uptime": "running"
        }
        
        # Determine overall health
        if "error" in kb_status or "error" in model_status or "error" in api_status:
            health_data["status"] = "degraded"
            return jsonify(health_data), 503
        
        return jsonify(health_data), 200
        
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return jsonify({
            "status": "unhealthy",
            "timestamp": datetime.now().isoformat(),
            "error": str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5002)
