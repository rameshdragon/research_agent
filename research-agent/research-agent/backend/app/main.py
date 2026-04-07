from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(title="Multi-Agent Research System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Multi-Agent Research API is running!"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/research")
async def research(query: dict):
    """Research endpoint - receives query, returns report"""
    user_query = query.get("query", "")
    
    if not user_query:
        return {"error": "Query is required"}
    
    print(f"\n{'='*60}")
    print(f"RESEARCH REQUEST: {user_query}")
    print(f"{'='*60}\n")
    
    from app.workflows.research_workflow import ResearchWorkflow
    
    workflow = ResearchWorkflow()
    result = await workflow.run(user_query)
    
    return {
        "query": user_query,
        "report": result["final_report"],
        "num_sources": len(result["web_articles"]) + len(result["papers"]),
        "web_articles": len(result["web_articles"]),
        "papers": len(result["papers"])
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", 8000)),
        reload=True
    )
