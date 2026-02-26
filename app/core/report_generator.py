from services.llm_service import generate_structured_report
from services.search_service import search_web_multi_intent
from utils.logger import setup_logger

logger = setup_logger(__name__)


def generate_report(drug_name: str) -> dict:
    sources = search_web_multi_intent(drug_name)

    report = generate_structured_report(
        drug_name=drug_name,
        sources=sources,
    )
    logger.info(f"Report for {drug_name} generated with crawling {len(sources)} sources.")
    return {
        "drug": drug_name,
        "report": report,
        "sources": [
            {"title": s["title"], "url": s["url"], "score": s["score"]}
            for s in sources
        ],
    }
