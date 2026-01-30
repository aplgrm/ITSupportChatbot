# IT Support Chatbot

A comprehensive IT support chatbot with dark mode, multiple AI models, and extensive knowledge base for housing support services. Features intelligent routing between Internal IT Manager and External MSP support.

## Features

- **🤖 Multi-Model Support**: Switch between OpenAI o4-mini, Llama-70B, and Mixtral models
- **🌙 Dark Mode**: Toggle between light and dark themes with persistent preferences
- **💬 Modern UI**: Responsive chat interface with company branding
- **📚 Comprehensive Knowledge Base**: IT support procedures, HIPAA compliance, security training
- **🔄 Conversation Persistence**: Chat history saved locally with clear conversation option
- **⚡ Smart Routing**: Distinguishes between Internal IT Manager and External MSP responsibilities
- **📊 Model Comparison**: Track performance metrics across different models
- **🔒 Secure Configuration**: API keys properly managed with environment variables

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Up Environment (IMPORTANT)
```bash
cp .env.example .env
# Edit .env with your API keys - NEVER commit .env to version control!
```

### 3. Configure API Keys
Edit your `.env` file with your actual API keys:

```env
# Replicate API Configuration
REPLICATE_API_KEY=your_actual_replicate_api_key_here
REPLICATE_BASE_URL=https://api.replicate.com/v1

# Supported Models
DEFAULT_MODEL=o4-mini

# Application Settings
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your_secret_key_here

# Logging
LOG_LEVEL=INFO
```

### 4. Run the Application
```bash
python app.py
```

### 5. Access the Chatbot
Open your browser and navigate to `http://localhost:5002`

## 🔒 Security Configuration

### CRITICAL: API Key Management

- ✅ `.env` file is included in `.gitignore` and will NEVER be committed
- ✅ Use `.env.example` as a template for required environment variables
- ✅ Never share or commit your actual `.env` file
- ✅ Generate new API keys if they're ever compromised

### Environment Variables Required

| Variable | Description | Example |
|----------|-------------|---------|
| `REPLICATE_API_KEY` | Your Replicate API key | `r8_...` |
| `REPLICATE_BASE_URL` | Replicate API endpoint | `https://api.replicate.com/v1` |
| `DEFAULT_MODEL` | Default AI model to use | `o4-mini` |
| `SECRET_KEY` | Flask session secret | `random_string` |

## Project Structure

```
ITSupportChatbot/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template (SAFE to commit)
├── .env                  # Your actual secrets (NEVER commit - in .gitignore)
├── .gitignore            # Prevents sensitive files from being committed
├── README.md             # This file
├── models/
│   └── model_manager.py  # AI model management and Replicate API integration
├── knowledge/
│   └── housing_support_knowledge_base.py  # Comprehensive IT support knowledge
├── utils/
│   └── config.py         # Secure configuration management
├── templates/
│   └── index.html        # Modern web interface with dark mode
└── test_replicate.py     # API connection testing script
```

## API Endpoints

### Chat Endpoint
- **POST** `/api/chat`
- **Body**: `{"message": "your question", "model": "o4-mini"}`
- **Response**: `{"response": "AI response", "model": "used_model", "timestamp": "ISO timestamp"}`

### Models Endpoint
- **GET** `/api/models`
- **Response**: `{"models": ["o4-mini", "llama-70b", "mixtral"]}`

### Health Check Endpoint
- **GET** `/api/health`
- **Response**: System health status and component diagnostics
- **Status Codes**: 200 (healthy), 503 (degraded), 500 (unhealthy)

### Stats Endpoint
- **GET** `/api/stats`
- **Response**: Model performance statistics

## 🎯 Supported IT Topics

### Internal IT Manager Responsibilities
- **User & Access Management**: Account creation, password resets, access rights
- **First-Level Support**: Software help, email issues, printer setup
- **Internal Processes**: IT policies, procurement, hardware requests
- **Business Applications**: Internal apps, training, project management

### External MSP (Exigent) Responsibilities
- **Infrastructure & Network**: Servers, network equipment, VPN, backups
- **Advanced Technical Support**: Complex hardware, OS issues, database problems
- **Security & Compliance**: Firewalls, antivirus, HIPAA compliance
- **Cloud Services**: Azure/AWS, Office 365, cloud storage

### Additional Topics
- **Security Training**: KnowBe4 integration, mandatory training requirements
- **HIPAA Compliance**: Client documentation, privacy procedures
- **Emergency Protocols**: Incident response, emergency documentation
- **Grant Reporting**: Compliance, audit preparation, metrics tracking

## 🌙 Dark Mode Features

- Toggle between light and dark themes
- Persistent user preference (saved in localStorage)
- Smooth transitions and professional styling
- Optimized color contrast for both themes

## 🔧 Model Comparison

The system tracks usage metrics for each model:
- Total interactions
- Average response length
- Last used timestamp
- Success/failure rates

Use the stats panel (⚙️ button) in the web interface to compare model performance.

## 🚀 Deployment

### Production Deployment

1. **Set Production Environment**:
   ```env
   FLASK_ENV=production
   FLASK_DEBUG=False
   ```

2. **Use Production WSGI Server**:
   ```bash
   gunicorn -w 4 -b 0.0.0.0:5002 app:app
   ```

3. **Environment Security**:
   - Ensure `.env` file is properly secured
   - Use environment-specific API keys
   - Enable HTTPS in production

### Docker Deployment

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 5002

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5002", "app:app"]
```

## 🔒 Security Best Practices

### API Key Management
- ✅ Store API keys in environment variables only
- ✅ Never hard-code API keys in source code
- ✅ Use `.gitignore` to prevent committing sensitive files
- ✅ Rotate API keys regularly
- ✅ Use different keys for development and production

### Application Security
- ✅ Input validation and sanitization
- ✅ Rate limiting considerations for production
- ✅ Secure HTTPS communication in production
- ✅ Regular security updates for dependencies

## 🐛 Troubleshooting

### Common Issues

1. **API Connection Errors**
   - Verify `REPLICATE_API_KEY` is correct in `.env`
   - Check network connectivity
   - Ensure `.env` file exists and is properly formatted

2. **Model Not Available**
   - Check model configuration in `utils/config.py`
   - Verify Replicate API supports the model
   - Check API key permissions

3. **Empty Responses**
   - Check application logs for errors
   - Verify prompt formatting
   - Test with different models

4. **Environment Variable Issues**
   - Ensure `.env` file is in project root
   - Verify variable names match exactly
   - Check for typos in `.env` file

## 🧪 Testing API Connection

Run the test script to verify your API setup:
```bash
python test_replicate.py
```

This will test:
- API key validity
- Model availability
- Basic connectivity

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly (including security practices)
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

For issues with this chatbot system:
- Create an issue in the repository
- Contact your IT support team
- Check the application logs for detailed error information

---

**⚠️ IMPORTANT SECURITY REMINDER**: Never commit your `.env` file or share your API keys. Always use environment variables for sensitive configuration.
