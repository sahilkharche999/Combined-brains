
import openai
from config.settings import settings

openai.api_key = settings.OPENAI_API_KEY

def summarize_sources(drug_name: str, sources: list) -> str:
    content = "\n\n".join(
        f"Source: {s['url']}\nContent: {s.get('raw_content','')[:2000]}"
        for s in sources
    )

    prompt = f"""
You are a biomedical research assistant.

Using the sources below, generate a structured research report for the drug:
{drug_name}

Include sections:
1. Overview
2. Mechanism of Action
3. Related Research & Indications
4. Key Findings
5. Source Citations

Sources:
{content}
"""

    response = openai.ChatCompletion.create(
        model=settings.MODEL_NAME,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
