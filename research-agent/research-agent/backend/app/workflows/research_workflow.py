from langgraph.graph import StateGraph, END
from typing import TypedDict, List, Dict
from app.agents.web_searcher import WebSearchAgent
from app.agents.academic_finder import AcademicFinderAgent
from app.agents.analyst import AnalystAgent
from app.agents.writer import WriterAgent

class ResearchState(TypedDict):
    query: str
    web_articles: List[Dict]
    papers: List[Dict]
    analysis: Dict
    final_report: str
    current_step: str

class ResearchWorkflow:
    def __init__(self):
        self.web_searcher = WebSearchAgent()
        self.academic_finder = AcademicFinderAgent()
        self.analyst = AnalystAgent()
        self.writer = WriterAgent()
        
        self.workflow = self._build_workflow()
    
    def _build_workflow(self):
        """Build the LangGraph workflow"""
        workflow = StateGraph(ResearchState)
        
        workflow.add_node("web_search", self._web_search_node)
        workflow.add_node("academic_search", self._academic_search_node)
        workflow.add_node("analyze", self._analyze_node)
        workflow.add_node("write", self._write_node)
        
        workflow.set_entry_point("web_search")
        workflow.add_edge("web_search", "academic_search")
        workflow.add_edge("academic_search", "analyze")
        workflow.add_edge("analyze", "write")
        workflow.add_edge("write", END)
        
        return workflow.compile()
    
    async def _web_search_node(self, state: ResearchState) -> ResearchState:
        """Node: Web Search Agent"""
        print(f"\n{'='*50}")
        print(f"STEP 1: Web Search")
        print(f"{'='*50}")
        
        web_articles = await self.web_searcher.search(state["query"], max_results=10)
        
        state["web_articles"] = web_articles
        state["current_step"] = "web_search_complete"
        return state
    
    async def _academic_search_node(self, state: ResearchState) -> ResearchState:
        """Node: Academic Search Agent"""
        print(f"\n{'='*50}")
        print(f"STEP 2: Academic Search")
        print(f"{'='*50}")
        
        papers = await self.academic_finder.search(state["query"], max_results=5)
        
        state["papers"] = papers
        state["current_step"] = "academic_search_complete"
        return state
    
    async def _analyze_node(self, state: ResearchState) -> ResearchState:
        """Node: Analyst Agent"""
        print(f"\n{'='*50}")
        print(f"STEP 3: Analysis (AI Agent)")
        print(f"{'='*50}")
        
        analysis = await self.analyst.analyze(
            query=state["query"],
            web_articles=state["web_articles"],
            papers=state["papers"]
        )
        
        state["analysis"] = analysis
        state["current_step"] = "analysis_complete"
        return state
    
    async def _write_node(self, state: ResearchState) -> ResearchState:
        """Node: Writer Agent"""
        print(f"\n{'='*50}")
        print(f"STEP 4: Writing Report (AI Agent)")
        print(f"{'='*50}")
        
        report = await self.writer.write_report(
            query=state["query"],
            analysis=state["analysis"]
        )
        
        state["final_report"] = report
        state["current_step"] = "complete"
        return state
    
    async def run(self, query: str) -> Dict:
        """Run the complete research workflow"""
        print(f"\n{'#'*50}")
        print(f"STARTING RESEARCH WORKFLOW")
        print(f"Query: {query}")
        print(f"{'#'*50}")
        
        initial_state = {
            "query": query,
            "web_articles": [],
            "papers": [],
            "analysis": {},
            "final_report": "",
            "current_step": "starting"
        }
        
        final_state = await self.workflow.ainvoke(initial_state)
        
        print(f"\n{'#'*50}")
        print(f"WORKFLOW COMPLETE!")
        print(f"{'#'*50}\n")
        
        return final_state
