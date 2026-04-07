from app.tools.web_search import WebSearchTool
from typing import List, Dict

class WebSearchAgent:
    def __init__(self):
        self.search_tool = WebSearchTool()
        self.name = "Web Searcher"
    
    async def search(self, query: str, max_results: int = 10) -> List[Dict]:
        """Search the web and scrape content from top results"""
        print(f"[{self.name}] Searching for: {query}")
        
        search_results = self.search_tool.search(query, max_results=max_results)
        
        if not search_results:
            print(f"[{self.name}] No results found")
            return []
        
        print(f"[{self.name}] Found {len(search_results)} results")
        
        articles = []
        for idx, result in enumerate(search_results):
            print(f"[{self.name}] Scraping article {idx + 1}/{len(search_results)}: {result['title']}")
            
            full_content = self.search_tool.scrape_url(result['url'])
            
            if full_content:
                articles.append({
                    'title': result['title'],
                    'url': result['url'],
                    'snippet': result['snippet'],
                    'content': full_content,
                    'source_type': 'web',
                    'index': idx + 1
                })
                print(f"[{self.name}] ✓ Successfully scraped ({len(full_content)} chars)")
            else:
                print(f"[{self.name}] ✗ Failed to scrape")
        
        print(f"[{self.name}] Completed: {len(articles)} articles scraped successfully")
        return articles
