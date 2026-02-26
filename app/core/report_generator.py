from services.llm_service import generate_structured_report
from services.search_service import search_web_multi_intent
from utils.logger import setup_logger

logger = setup_logger(__name__)


def generate_report(drug_name: str) -> dict:
    logger.info("Initiating report generation")

    crawl_data = search_web_multi_intent(drug_name)
    sources = crawl_data["sources"]
    images = crawl_data["images"]

    report = generate_structured_report(drug_name, sources)

    return {
        "drug": drug_name,
        "report": report,
        "sources": [
            {"title": s["title"], "url": s["url"], "score": s["score"]}
            for s in sources
        ],
        "images": images,
    }
