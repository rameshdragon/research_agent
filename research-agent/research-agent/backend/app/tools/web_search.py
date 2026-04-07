from duckduckgo_search import DDGS
from typing import List, Dict
import requests
from bs4 import BeautifulSoup
from trafilatura import extract

class WebSearchTool:
    def __init__(self):
        self.ddgs = DDGS()
    
    def search(self, query: str, max_results: int = 10) -> List[Dict]:
        """Search the web using DuckDuckGo"""
        try:
            results = []
            search_results = self.ddgs.text(query, max_results=max_results)
            
            for result in search_results:
                results.append({
                    'title': result.get('title', ''),
                    'url': result.get('href', ''),
                    'snippet': result.get('body', ''),
                })
            
            return results
        except Exception as e:
            print(f"Search error: {e}")
            return []
    
    def scrape_url(self, url: str) -> str:
        """Scrape content from a URL"""
        try:
            response = requests.get(url, timeout=10, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            })
            
            content = extract(response.text)
            
            if content:
                return content
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            for script in soup(["script", "style"]):
                script.decompose()
            
            text = soup.get_text()
            
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = ' '.join(chunk for chunk in chunks if chunk)
            
            return text[:5000]
            
        except Exception as e:
            print(f"Scraping error for {url}: {e}")
            return ""
