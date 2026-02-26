from config.settings import settings
from openai import OpenAI

from utils.logger import setup_logger

logger = setup_logger(__name__)
client = OpenAI(
    api_key=settings.OPENAI_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)

SYSTEM_PROMPT = """
You are a biomedical research analyst assisting rare disease research.

Rules:
- You MUST ground every claim in the provided sources.
- You MUST NOT infer facts not supported by sources.
- If evidence is weak or missing, explicitly say "Insufficient evidence found".
- Prefer peer-reviewed and clinical sources.
- Use precise scientific language.
- Do NOT speculate.
"""

DEVELOPER_PROMPT = """
You will be given web-crawled sources related to a drug or biological target.

Tasks:
1. Extract only verifiable information.
2. Cross-check claims across sources.
3. Group findings into sections.
4. Attribute each claim with citations.
5. Separate facts, hypotheses, and research gaps.

Formatting:
- Markdown only
- Inline citations [S1], [S2], etc.
- Every section must contain at least one citation or explicitly state lack of evidence.
"""


def generate_structured_report(drug_name: str, sources: list[dict]) -> str:
    formatted_sources = []

    for idx, s in enumerate(sources, start=1):
        raw_content = s.get("raw_content") or ""
        if not raw_content.strip():
            continue

        formatted_sources.append(
            f"[S{idx}] {s['url']}\n{raw_content[:3000]}"
        )

    if not formatted_sources:
        return "No reliable sources with extractable content were found."
    user_prompt = f"""
        Generate a structured research report for: {drug_name}
        
        Required sections:
        1. Biological Overview
        2. Mechanism of Action
        3. Disease Associations
        4. Therapeutic Approaches
        5. Relevant Compounds & Companies
        6. Research Gaps
        7. Source Traceability
        
        Sources:
        {chr(10).join(formatted_sources)}
    """
    logger.info(f"Prompt generated for AI Engine : \n{user_prompt}")

    # noinspection PyTypeChecker
    response = client.chat.completions.create(
        model=settings.MODEL_NAME,
        temperature=settings.TEMPERATURE,
        top_p=settings.TOP_P,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "developer", "content": DEVELOPER_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
    )
    logger.info(f"AI Engine call finished, response ID: {response.id}")
    return response.choices[0].message.content
