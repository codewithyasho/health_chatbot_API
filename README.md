# Patient Health Chatbot

An AI-powered health assistant chatbot built with FastAPI and LangChain that provides general health information, wellness advice, and supportive guidance for health-related questions.

## Overview

This project leverages advanced language models (via Ollama or Groq) combined with LangGraph for stateful conversation management. It provides a REST API endpoint for interacting with an intelligent health assistant that can handle follow-up questions and maintain conversation context.

## Prerequisites

- Python 3.12 or higher
- Ollama (for local LLM) or Groq API key (for cloud LLM)
- pip or your preferred Python package manager

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd patient_health_chatbot
```

### 2. Create and activate virtual environment

```bash
# On Windows
python -m venv .venv
.venv\Scripts\Activate.ps1

# On macOS/Linux
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Or with uv (faster):

```bash
uv pip install -r requirements.txt
```

### 4. Set up environment variables

Create a `.env` file in the project root:

```env
# For Groq API (optional)
GROQ_API_KEY=your_groq_api_key_here

# For Ollama (ensure Ollama is running locally)
OLLAMA_HOST=http://localhost:11434
```

## Setup

### Using Local Ollama

1. **Install Ollama** from [ollama.ai](https://ollama.ai)

2. **Download the model**:

   ```bash
   ollama pull deepseek-v3.1:671b-cloud
   ```

3. **Start Ollama**:

   ```bash
   ollama serve
   ```

4. **Run the chatbot** (see Usage section)

### Using Groq Cloud

1. **Get an API key** from [console.groq.com](https://console.groq.com)

2. **Update `main.py`** to use Groq instead of Ollama:

   ```python
   # Replace:
   llm = ChatOllama(model="deepseek-v3.1:671b-cloud", temperature=0.4)
   
   # With:
   llm = ChatGroq(model="mixtral-8x7b-32768", temperature=0.4)
   ```

3. **Add GROQ_API_KEY** to your `.env` file

## Usage

### Run the API Server

```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

The server will start at `http://localhost:8000`

### API Endpoints

#### 1. Health Check

```bash
GET /
```

**Response**:

```json
{
  "message": "Welcome to the Health Chatbot API. Use the /chat endpoint to interact with the AI health assistant."
}
```

#### 2. Chat Endpoint

```bash
POST /chat
Content-Type: application/json

{
  "user_query": "I have a headache and fever, what should I do?"
}
```

**Response**:

```json
{
  "response": "Based on your symptoms, here's what I recommend..."
}
```

### Example Usage with curl

```bash
# Health check
curl http://localhost:8000/

# Ask a health question
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"user_query": "What should I do for a sore throat?"}'
```

### Example Usage with Python

```python
import requests

url = "http://localhost:8000/chat"
payload = {
    "user_query": "I have been feeling tired lately, what could be the cause?"
}

response = requests.post(url, json=payload)
print(response.json())
```

## Project Structure

```
patient_health_chatbot/
├── app.py              # FastAPI application and endpoints
├── main.py             # LLM agent initialization and configuration
├── requirements.txt    # Python dependencies
├── pyproject.toml      # Project metadata and dependencies (modern)
├── .env               # Environment variables (create this)
├── .venv/             # Virtual environment (auto-created)
└── README.md          # This file
```

## File Descriptions

### `app.py`

- Defines FastAPI application
- Implements REST API endpoints
- Handles `/` (home) and `/chat` (chat) endpoints
- Manages request validation and error handling

### `main.py`

- Initializes the LLM (Language Model)
- Configures the AI agent with system prompt
- Sets up conversation memory management
- Can be run standalone for testing

## Dependencies

| Package | Purpose |
|---------|---------|
| `fastapi` | Web framework for building REST APIs |
| `uvicorn` | ASGI server for running FastAPI |
| `langchain` | LLM orchestration and chaining |
| `langchain-community` | Community integrations for LangChain |
| `langchain-ollama` | Ollama integration with LangChain |
| `langchain-groq` | Groq integration with LangChain |
| `python-dotenv` | Environment variable management |

## Configuration

### Model Parameters (in `main.py`)

```python
llm = ChatOllama(model="deepseek-v3.1:671b-cloud", temperature=0.4)
```

- **model**: The LLM to use. Options vary by provider
- **temperature**: Controls randomness (0.0 = deterministic, 1.0 = creative)

### System Prompt (in `main.py`)

Modify the `prompt` variable to customize the AI's behavior and guidelines.

## Troubleshooting

### "Connection refused" error when using Ollama

- Ensure Ollama is running: `ollama serve`
- Check that Ollama is accessible at `http://localhost:11434`

### "GROQ_API_KEY not found" error

- Ensure your `.env` file has `GROQ_API_KEY=your_key`
- Use `load_dotenv()` is already called in `main.py`

### Agent not responding

- Check that the LLM model is working: `ollama pull deepseek-v3.1:671b-cloud`
- Verify API keys if using Groq
- Check logs and increase timeout if model is slow

## Development

### Running in Development Mode

```bash
uvicorn app:app --reload
```

The `--reload` flag enables auto-restart when files change.

### Testing the Agent Directly

```bash
python main.py
```

This runs a sample query through the agent directly (useful for debugging).

## Support

For issues or questions:

1. Check the troubleshooting section above
2. Review error messages in the console
3. Ensure all dependencies are installed correctly
4. Verify API keys if using cloud LLMs
