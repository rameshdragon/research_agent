from app.utils.llm import HuggingFaceLLM
from langchain.prompts import PromptTemplate
from typing import Dict

class WriterAgent:
    def __init__(self):
        self.llm = HuggingFaceLLM()
        self.name = "Writer"
        
        self.prompt_template = PromptTemplate(
            input_variables=["query", "analysis", "num_sources"],
            template="""You are a professional research writer. Based on the analysis below, write a comprehensive research report about "{query}".

ANALYSIS FROM RESEARCH TEAM:
{analysis}

Write a well-structured report that:
1. Starts with a brief introduction
2. Discusses the main trends and developments
3. Highlights areas of consensus among sources
4. Notes any conflicts or disagreements
5. Identifies gaps in current research
6. Ends with a brief conclusion

IMPORTANT: 
- Use clear section headers
- Reference sources using [1], [2], [3] etc. throughout your report
- Write in a professional but accessible tone
- The report should be comprehensive but concise
- Total sources analyzed: {num_sources}

Begin your report now:
"""
        )
    
    async def write_report(self, query: str, analysis: Dict) -> str:
        """Generate final research report based on analysis"""
        print(f"[{self.name}] Writing research report")
        
        formatted_prompt = self.prompt_template.format(
            query=query,
            analysis=analysis.get('analysis', ''),
            num_sources=analysis.get('num_sources', 0)
        )
        
        print(f"[{self.name}] Generating report with LLM")
        
        report = self.llm.generate(formatted_prompt)
        
        if not report:
            print(f"[{self.name}] LLM returned empty response")
            return "Unable to generate report."
        
        print(f"[{self.name}] Report complete ({len(report)} chars)")
        
        report += "\n\n---\n\n## Sources\n\n"
        
        sources = analysis.get('sources', [])
        for i, source in enumerate(sources, 1):
            if source.get('source_type') == 'web':
                report += f"[{i}] {source.get('title', 'Untitled')} - {source.get('url', 'N/A')}\n"
            else:
                authors = ', '.join(source.get('authors', []))
                report += f"[{i}] {source.get('title', 'Untitled')} by {authors}\n"
        
        return report
