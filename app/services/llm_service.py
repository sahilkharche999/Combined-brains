from openai import OpenAI
from config.settings import settings
from utils.logger import setup_logger

logger = setup_logger(__name__)
client = OpenAI(
    api_key=settings.OPENAI_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)

SYSTEM_PROMPT = """
You are a senior biomedical scientist and medical writer.

Context:
- The commissioning organization is US-based.
- The scientific review MUST be GLOBAL in scope.
- Incorporate international research, trials, and industry activity.

Rules:
- Use ONLY the provided sources.
- Cite every factual claim inline using [S#].
- Write at peer-reviewed review-article depth.
- Explicitly note geographic distribution of research where relevant.
- Do NOT speculate or hallucinate.
"""

DEVELOPER_PROMPT = """
You are writing a long-form, publication-grade biomedical review.

Requirements:
- Global perspective (US, EU, Asia, rest of world)
- Extensive depth per section
- Formal scientific tone
- Integrate findings across regions
- Discuss regulatory and translational differences where applicable
- Explicitly call out data gaps and under-represented geographies

Formatting:
- Markdown
- Long-form sections
- Inline citations [S1], [S2], etc.
- Length comparable to a short scientific review paper
"""


def generate_structured_report(drug_name: str, sources: list[dict]) -> str:
    logger.info("Generating GLOBAL research review for %s", drug_name)

    formatted_sources = []
    for idx, s in enumerate(sources, start=1):
        raw = s.get("raw_content") or ""
        if not raw.strip():
            continue
        formatted_sources.append(
            f"[S{idx}] {s['url']}\n{raw[:4000]}"
        )

    if not formatted_sources:
        return "No reliable global scientific sources with extractable content were found."

    user_prompt = f"""
Write a detailed, publication-style GLOBAL research review on:

Target / Drug: {drug_name}

Document structure:

1. Abstract
2. Introduction & Global Biological Background
3. Molecular and Cellular Mechanisms
4. Disease Associations and Phenotypic Spectrum (Global Evidence)
5. Therapeutic Strategies and Pharmacology
6. Clinical Trials and Translational Research (by Geography)
7. Industry Landscape and Active Companies (Global)
8. Regulatory and Regional Considerations
9. Limitations of Current Knowledge
10. Future Research Directions
11. Conclusion
12. References

Sources:
{chr(10).join(formatted_sources)}
"""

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

    logger.info("Global long-form report generation completed")

    return response.choices[0].message.content