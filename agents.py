
from rag import retrieve
import ollama

def research_agent(query):
    papers = retrieve(query)
    context = "\n".join(papers)

    prompt = f"""
You are an AI Research Copilot.

Research Context:
{context}

User Question:
{query}

Give:
1. Explanation
2. Existing methods
3. Possible new solution
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role":"user","content":prompt}]
    )

    return response["message"]["content"]
