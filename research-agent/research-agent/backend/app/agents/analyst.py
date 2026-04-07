from app.utils.llm import HuggingFaceLLM
from langchain.prompts import PromptTemplate
from typing import List, Dict

class AnalystAgent:
    def __init__(self):
        self.llm = HuggingFaceLLM()
        self.name = "Analyst"
        
        self.prompt_template = PromptTemplate(
            input_variables=["query", "sources"],
            template="""You are a research analyst. I have collected the following sources about "{query}":

{sources}

Please analyze these sources and provide:

1. **Main Trends**: What are the 3-5 key developments or themes? List each trend with supporting source numbers.

2. **Consensus**: What do multiple sources agree on? Include source citations.

3. **Conflicts**: Where do sources disagree or contradict each other? Be specific about which sources conflict.

4. **Gaps**: What important aspects are missing from these sources?

Format your response clearly with headers. Reference sources using [1], [2], etc.
"""
        )
    
    async def analyze(self, query: str, web_articles: List[Dict], papers: List[Dict]) -> Dict:
        """Analyze all sources using LLM to identify trends, consensus, conflicts"""
        print(f"[{self.name}] Analyzing {len(web_articles)} web articles and {len(papers)} papers")
        
        sources_text = self._format_sources(web_articles, papers)
        
        formatted_prompt = self.prompt_template.format(
            query=query,
            sources=sources_text
        )
        
        print(f"[{self.name}] Sending {len(sources_text)} chars to LLM for analysis")
        
        analysis_text = self.llm.generate(formatted_prompt)
        
        if not analysis_text:
            print(f"[{self.name}] LLM returned empty response")
            return {
                'analysis': 'Unable to generate analysis',
                'sources': web_articles + papers
            }
        
        print(f"[{self.name}] Analysis complete ({len(analysis_text)} chars)")
        
        return {
            'query': query,
            'analysis': analysis_text,
            'sources': web_articles + papers,
            'num_sources': len(web_articles) + len(papers)
        }
    
    def _format_sources(self, web_articles: List[Dict], papers: List[Dict]) -> str:
        """Format all sources into numbered list for LLM"""
        sources_text = ""
        
        for i, article in enumerate(web_articles, 1):
            sources_text += f"""[Source {i}] {article.get('title', 'Untitled')}
URL: {article.get('url', 'N/A')}
Content: {article.get('content', article.get('snippet', ''))[:800]}...

"""
        
        start_num = len(web_articles) + 1
        for i, paper in enumerate(papers, start_num):
            authors = ', '.join(paper.get('authors', []))
            sources_text += f"""[Source {i}] {paper.get('title', 'Untitled')}
Authors: {authors}
Abstract: {paper.get('abstract', 'N/A')}

"""
        
        return sources_text
