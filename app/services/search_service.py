from urllib.parse import urlparse

from config.settings import settings
from tavily import TavilyClient
from utils.logger import setup_logger

logger = setup_logger(__name__)

HIGH_CONFIDENCE_DOMAINS = {
    "nih.gov": 2,
    "nature.com": 2,
    "cell.com": 2,
    "clinicaltrials.gov": 2,
    "ncbi.nlm.nih.gov": 2,
    "who.int": 2,
}


def _domain_score(url: str) -> int:
    domain = urlparse(url).netloc
    for d, score in HIGH_CONFIDENCE_DOMAINS.items():
        if d in domain:
            return score
    return 0


def search_web_multi_intent(drug_name: str) -> list[dict]:
    client = TavilyClient(api_key=settings.TAVILY_API_KEY)

    queries = [
        f"{drug_name} biological function mechanism",
        f"{drug_name} disease association rare disorder",
        f"{drug_name} potassium channel inhibitor",
        f"{drug_name} clinical trial",
        f"{drug_name} pharmaceutical company compound",
    ]
    logger.info(f"Generating search queries for drug: {drug_name}")
    logger.info(f"Generated queries: \n{queries}")

    collected = {}

    for query in queries:
        response = client.search(
            query=query,
            max_results=settings.MAX_RESULTS_PER_QUERY,
            include_raw_content=True,
            exclude_domains=settings.EXCLUDE_DOMAINS,
        )

        for r in response.get("results", []):
            url = r["url"]
            if url not in collected:
                collected[url] = {
                    "title": r.get("title"),
                    "url": url,
                    "raw_content": r.get("raw_content", ""),
                    "score": _domain_score(url),
                }
    logger.info(f"Collected {len(collected)} search queries")
    return sorted(collected.values(), key=lambda x: x["score"], reverse=True)
