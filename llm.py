import requests

def generate_sar(customer, summary, typology):

    prompt = f"""
You are an AML compliance officer.

Write a concise Suspicious Activity Report (SAR).

Rules:
- Do NOT repeat paragraphs
- Max 300 words
- Professional regulatory tone
- Use sections: Customer, Summary, Suspicion, Recommendation
- No extra disclaimers

Customer:
{customer}

Transaction Summary:
{summary}

Indicators:
{typology}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.2,
                "num_predict": 400
            }
        }
    )

    result = response.json()["response"]

    return result.strip(), prompt
