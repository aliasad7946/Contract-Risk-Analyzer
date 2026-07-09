import requests

OLLAMA_URL = "http://localhost:11434/api/generate"


def analyze_contract(text):

    print("===== AI FUNCTION STARTED =====")

    prompt = f"""
You are an experienced corporate lawyer.

Analyze the following contract.

Provide:

1. Executive Summary

2. Legal Risks

3. Missing Clauses

4. Negotiation Recommendations

Contract:

{text}
"""

    print("Sending request to Ollama...")

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    print("STATUS:", response.status_code)
    print("TEXT:", response.text)

    response.raise_for_status()

    return response.json()["response"]