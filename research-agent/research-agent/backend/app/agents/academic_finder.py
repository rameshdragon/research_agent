from app.tools.arxiv_search import ArxivSearchTool
from typing import List, Dict

class AcademicFinderAgent:
    def __init__(self):
        self.search_tool = ArxivSearchTool()
        self.name = "Academic Finder"
    
    async def search(self, query: str, max_results: int = 5) -> List[Dict]:
        """Search arXiv for academic papers"""
        print(f"[{self.name}] Searching arXiv for: {query}")
        
        papers = self.search_tool.search(query, max_results=max_results)
        
        if not papers:
            print(f"[{self.name}] No papers found")
            return []
        
        print(f"[{self.name}] Found {len(papers)} papers")
        
        for paper in papers:
            print(f"[{self.name}] ✓ {paper['title']}")
        
        print(f"[{self.name}] Completed: {len(papers)} papers retrieved")
        return papers
