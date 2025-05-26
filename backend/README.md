# Backend - Environmental Guidelines LLM Chatbot

FastAPI backend for the Environmental Guidelines LLM Chatbot.

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
```

4. Run the application:
```bash
uvicorn main:app --reload
```

## API Endpoints

- `GET /` - Health check
- `POST /chat` - Chat with the bot
- `GET /documents` - List available documents
- `POST /auth/login` - User authentication
- `GET /languages` - Supported languages

## Environment Variables

- `DATABASE_URL` - PostgreSQL connection string
- `SECRET_KEY` - JWT secret key
- `OPENAI_API_KEY` - OpenAI API key (if using OpenAI)
- `ENVIRONMENT` - Development/Production environment
