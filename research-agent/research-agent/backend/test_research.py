import requests
import json

# Test the backend API
url = "http://localhost:8000/research"

query = {
    "query": "quantum computing trends"
}

print("Sending research request...")
print(f"Query: {query['query']}\n")

response = requests.post(url, json=query)

if response.status_code == 200:
    result = response.json()
    print("="*60)
    print("RESEARCH COMPLETE!")
    print("="*60)
    print(f"\nQuery: {result['query']}")
    print(f"Total Sources: {result['num_sources']}")
    print(f"Web Articles: {result['web_articles']}")
    print(f"Academic Papers: {result['papers']}")
    print(f"\nREPORT:\n{result['report']}")
else:
    print(f"Error: {response.status_code}")
    print(response.text)
