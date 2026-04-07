# Multi-Agent Research System - Backend

## What This Does

A multi-agent AI research system that:
1. **Agent 1 (Web Searcher)**: Searches Google and scrapes 10 articles
2. **Agent 2 (Academic Finder)**: Finds 5 research papers from arXiv
3. **Agent 3 (Analyst)**: Uses Mixtral AI to analyze all sources
4. **Agent 4 (Writer)**: Uses Mixtral AI to write a professional report

## Setup Instructions

### 1. Install Python 3.12
Make sure you have Python 3.12 installed.

### 2. Create Virtual Environment
```bash
cd backend
python -m venv venv
```

### 3. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\Activate.ps1
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Environment Variables
The `.env` file is already created with your Hugging Face token.

## Running the Backend

### Start the Server
```bash
python -m app.main
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

### Test the Server

Open browser: http://localhost:8000

You should see:
```json
{"message": "Multi-Agent Research API is running!"}
```

## Testing the Research System

### Option 1: Using the Test Script

Open a NEW terminal:
```bash
cd backend
venv\Scripts\Activate.ps1
python test_research.py
```

This will:
- Send a query: "quantum computing trends"
- Run all 4 agents
- Display the final report

### Option 2: Using curl/Postman

```bash
curl -X POST http://localhost:8000/research \
  -H "Content-Type: application/json" \
  -d '{"query": "quantum computing trends"}'
```

### Option 3: Using Python Requests

```python
import requests

response = requests.post(
    "http://localhost:8000/research",
    json={"query": "artificial intelligence trends"}
)

print(response.json()["report"])
```

## API Endpoints

### GET /
Health check - returns API status

### GET /health
Returns `{"status": "healthy"}`

### POST /research
**Request:**
```json
{
  "query": "your research topic"
}
```

**Response:**
```json
{
  "query": "your research topic",
  "report": "Full research report with citations...",
  "num_sources": 15,
  "web_articles": 10,
  "papers": 5
}
```

## Project Structure

```
backend/
├── .env                    # Your Hugging Face API token
├── requirements.txt        # Python dependencies
├── test_research.py       # Test script
├── app/
│   ├── __init__.py
│   ├── main.py            # FastAPI application
│   ├── tools/             # Search & scraping tools
│   │   ├── web_search.py
│   │   └── arxiv_search.py
│   ├── agents/            # 4 AI agents
│   │   ├── web_searcher.py
│   │   ├── academic_finder.py
│   │   ├── analyst.py
│   │   └── writer.py
│   ├── utils/             # LLM wrapper
│   │   └── llm.py
│   └── workflows/         # LangGraph orchestration
│       └── research_workflow.py
```

## Troubleshooting

### Port Already in Use
If port 8000 is taken, edit `.env`:
```
PORT=8001
```

### LLM Errors
Check your Hugging Face token in `.env`

### Import Errors
Make sure virtual environment is activated:
```bash
venv\Scripts\Activate.ps1
```

## What Happens When You Run a Query

1. **Web Searcher**: Searches DuckDuckGo, scrapes 10 articles (takes ~30 seconds)
2. **Academic Finder**: Searches arXiv for 5 papers (takes ~5 seconds)
3. **Analyst**: Mixtral AI analyzes all 15 sources (takes ~10 seconds)
4. **Writer**: Mixtral AI writes final report (takes ~15 seconds)

**Total time: ~1 minute**

## Next Steps

- Build React frontend for chat interface
- Add streaming support for real-time updates
- Add WebSocket for live progress tracking
- Deploy to production

## Your Hugging Face Token

Already configured in `.env`:
```
HUGGINGFACE_API_TOKEN=your_huggingface_token_here
```

This token is used to call Mixtral AI for analysis and writing.
