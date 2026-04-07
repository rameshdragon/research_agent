import requests
from typing import List, Dict
import xml.etree.ElementTree as ET

class ArxivSearchTool:
    def __init__(self):
        self.base_url = "http://export.arxiv.org/api/query"
    
    def search(self, query: str, max_results: int = 5) -> List[Dict]:
        """Search arXiv for academic papers"""
        try:
            params = {
                'search_query': f'all:{query}',
                'start': 0,
                'max_results': max_results,
                'sortBy': 'submittedDate',
                'sortOrder': 'descending'
            }
            
            print(f"[ArxivTool] Searching for: {query}")
            
            response = requests.get(self.base_url, params=params, timeout=10)
            
            if response.status_code != 200:
                print(f"[ArxivTool] Error: Status {response.status_code}")
                return []
            
            root = ET.fromstring(response.content)
            
            namespace = {'atom': 'http://www.w3.org/2005/Atom'}
            
            papers = []
            entries = root.findall('atom:entry', namespace)
            
            for idx, entry in enumerate(entries):
                title = entry.find('atom:title', namespace)
                summary = entry.find('atom:summary', namespace)
                published = entry.find('atom:published', namespace)
                
                authors = []
                for author in entry.findall('atom:author', namespace):
                    name = author.find('atom:name', namespace)
                    if name is not None:
                        authors.append(name.text)
                
                pdf_link = None
                for link in entry.findall('atom:link', namespace):
                    if link.get('title') == 'pdf':
                        pdf_link = link.get('href')
                        break
                
                id_link = entry.find('atom:id', namespace)
                arxiv_id = id_link.text if id_link is not None else None
                
                if title is not None and summary is not None:
                    papers.append({
                        'title': title.text.strip().replace('\n', ' '),
                        'authors': authors,
                        'abstract': summary.text.strip().replace('\n', ' '),
                        'published': published.text if published is not None else 'Unknown',
                        'pdf_url': pdf_link,
                        'arxiv_url': arxiv_id,
                        'source_type': 'academic',
                        'index': idx + 1
                    })
            
            print(f"[ArxivTool] Found {len(papers)} papers")
            return papers
            
        except Exception as e:
            print(f"[ArxivTool] Error: {e}")
            return []
