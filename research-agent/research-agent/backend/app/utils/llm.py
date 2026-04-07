from langchain_community.llms import HuggingFaceEndpoint
import os

class HuggingFaceLLM:
    def __init__(self, token: str = None):
        """Initialize Hugging Face LLM using LangChain"""
        self.token = token or os.getenv("HUGGINGFACE_API_TOKEN")
        
        self.llm = HuggingFaceEndpoint(
            repo_id="mistralai/Mixtral-8x7B-Instruct-v0.1",
            huggingfacehub_api_token=self.token,
            max_new_tokens=1000,
            temperature=0.7,
            top_p=0.9
        )
    
    def generate(self, prompt: str) -> str:
        """Generate text completion"""
        try:
            response = self.llm.invoke(prompt)
            return response
        except Exception as e:
            print(f"[LLM Error] {e}")
            return ""
