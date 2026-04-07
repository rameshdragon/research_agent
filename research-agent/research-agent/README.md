# Research Agent

Multi-Agent AI Research Intelligence Platform

## Overview
Automated research system using LangGraph orchestration with 4 specialized agents for web scraping, academic paper retrieval, AI-powered analysis, and professional report generation.

## Tech Stack
- **Backend:** Python, FastAPI, LangChain, LangGraph, Hugging Face Mixtral
- **Frontend:** React, Axios, React Markdown
- **Data Sources:** DuckDuckGo Search, arXiv API
- **AI Model:** Mixtral-8x7B-Instruct

## Project Structure

```
research-agent/
├── README.md          
├── backend/           ← Python FastAPI + 4 AI agents
│   ├── app/
│   ├── requirements.txt
│   ├── .env          ← Add your Hugging Face token here
│   └── test_research.py
└── frontend/          ← React chat interface
    ├── src/
    ├── public/
    └── package.json
```

## Quick Start

### Prerequisites
- Python 3.8+
- Node.js 14+
- Hugging Face API token ([Get one free here](https://huggingface.co/settings/tokens))

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\Activate.ps1
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Add your Hugging Face token to .env file
# Edit backend/.env and add your token:
# HUGGINGFACE_API_TOKEN=hf_your_token_here

# Start backend
python -m app.main
```

**Backend runs on:** http://localhost:8000

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start frontend
npm start
```

**Frontend opens at:** http://localhost:3000

## How It Works

### 4-Agent Architecture:

1. **Web Searcher Agent**
   - Searches DuckDuckGo for relevant articles
   - Scrapes 10 web pages using BeautifulSoup
   - Extracts main content (~30,000 chars)

2. **Academic Finder Agent**
   - Searches arXiv for research papers
   - Retrieves 5 academic papers with abstracts
   - Provides peer-reviewed sources

3. **Analyst Agent** (AI-Powered)
   - Uses Mixtral LLM to analyze all 15 sources
   - Identifies trends, consensus, conflicts, and gaps
   - Creates structured analysis

4. **Writer Agent** (AI-Powered)
   - Uses Mixtral LLM to write professional report
   - Includes introduction, findings, and conclusion
   - Adds citations and source list

### Workflow:
```
User Query → Web Search → Academic Search → AI Analysis → AI Writing → Final Report
```

## Features

- ✅ Real-time web search (always current data)
- ✅ Academic paper integration (arXiv)
- ✅ AI-powered analysis (Mixtral LLM)
- ✅ Citation tracking
- ✅ Conflict detection between sources
- ✅ Research gap identification
- ✅ Beautiful chat interface
- ✅ Markdown-formatted reports

## Example Queries

- "What are the latest trends in quantum computing?"
- "Recent developments in artificial intelligence"
- "Climate change mitigation strategies"
- "Advances in cancer immunotherapy"

## API Endpoints

### GET /
Health check

### GET /health
Returns API status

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

## Configuration

### Backend (.env)
```
HUGGINGFACE_API_TOKEN=your_token_here
HOST=0.0.0.0
PORT=8000
```

Get your free Hugging Face token: https://huggingface.co/settings/tokens

### Frontend
Backend URL is configured in `src/App.js` (default: http://localhost:8000)

## Testing

### Test Backend Only
```bash
cd backend
python test_research.py
```

## Technologies

### Backend
- FastAPI - Async web framework
- LangChain - LLM framework
- LangGraph - Agent orchestration
- Hugging Face - Mixtral LLM API
- DuckDuckGo Search - Web search
- arXiv API - Academic papers
- BeautifulSoup - Web scraping
- Trafilatura - Content extraction

### Frontend
- React 18 - UI framework
- Axios - HTTP client
- React Markdown - Report formatting
- CSS3 - Styling and animations

## Performance

**Average research time:** ~60 seconds

- Web search: 15-30 seconds (10 articles)
- Academic search: 5 seconds (5 papers)
- AI analysis: 10-15 seconds
- Report writing: 15-20 seconds

## Use Cases

### Professional Applications
- **Researchers:** Literature review automation
- **Consultants:** Market research and analysis
- **Journalists:** Background research with citations
- **Students:** Academic research assistance
- **Analysts:** Industry trend analysis

### Value Proposition
- Reduces 5-10 hours of manual research to 1 minute
- Provides verified sources with URLs
- Identifies conflicts between sources
- Highlights research gaps
- Generates professional reports with citations

## Similar Products

- Perplexity.ai - AI search ($3B valuation)
- Consensus.app - Academic research tool
- Elicit.org - AI research assistant

## Future Enhancements

- [ ] WebSocket for real-time progress updates
- [ ] Streaming response (word-by-word display)
- [ ] PDF export functionality
- [ ] User authentication
- [ ] Research history storage
- [ ] Custom data source integration
- [ ] Multi-language support

## License

MIT License - Use however you want!

## Author

Built with ❤️ using LangChain, Hugging Face, and React

## Troubleshooting

### Backend won't start
- Check Python version: `python --version` (need 3.8+)
- Activate virtual environment
- Install dependencies: `pip install -r requirements.txt`

### "No module named 'app'"
- Make sure you're in the backend directory
- Run: `python -m app.main` (not `python app/main.py`)

### Frontend won't start
- Check Node version: `node --version` (need 14+)
- Install dependencies: `npm install`
- Clear cache: `npm cache clean --force`

### "Connection Error" in frontend
- Make sure backend is running on http://localhost:8000
- Check backend terminal for errors

### LLM Errors
- Verify your Hugging Face token in `backend/.env`
- Test token at: https://huggingface.co/settings/tokens

---

⭐ Star this repo if you find it useful!
