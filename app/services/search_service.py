from urllib.parse import urlparse

from config.settings import settings
from tavily import TavilyClient
from utils.logger import setup_logger

logger = setup_logger(__name__)

HIGH_CONFIDENCE_DOMAINS = {
    # Global peer-reviewed & regulatory
    "nih.gov": 5,
    "ncbi.nlm.nih.gov": 5,
    "nature.com": 5,
    "cell.com": 5,
    "science.org": 5,
    "nejm.org": 5,
    "thelancet.com": 5,

    # Global clinical & regulatory
    "clinicaltrials.gov": 5,
    "ema.europa.eu": 5,
    "fda.gov": 4,
    "who.int": 4,

    # International research bodies
    "cam.ac.uk": 4,
    "ox.ac.uk": 4,
    "edu.au": 4,
    "mpg.de": 4,
    "cnrs.fr": 4,
    "riken.jp": 4,
}


def _domain_score(url: str) -> int:
    domain = urlparse(url).netloc
    score = 1
    for d, s in HIGH_CONFIDENCE_DOMAINS.items():
        if d in domain:
            score = s
            break
    return score


def search_web_multi_intent(drug_name: str) -> dict:
    client = TavilyClient(api_key=settings.TAVILY_API_KEY)

    queries = [
        f"{drug_name} molecular biology mechanism",
        f"{drug_name} review article",
        f"{drug_name} disease association rare disorder",
        f"{drug_name} pharmacology therapeutic strategy",
        f"{drug_name} clinical trial OR translational research",
        f"{drug_name} biotechnology company OR pharmaceutical company",
        f"{drug_name} protein structure OR pathway diagram",
    ]

    collected_sources = {}
    image_urls: set[str] = set()

    for query in queries:
        logger.info("Executing global query: %s", query)

        response = client.search(
            query=query,
            max_results=settings.MAX_RESULTS_PER_QUERY,
            include_raw_content=True,
            exclude_domains=settings.EXCLUDE_DOMAINS,
        )

        for r in response.get("results", []):
            url = r.get("url")
            if not url:
                continue

            score = _domain_score(url)

            if url not in collected_sources:
                collected_sources[url] = {
                    "title": r.get("title"),
                    "url": url,
                    "raw_content": r.get("raw_content"),
                    "score": score,
                }

            for img in r.get("images") or []:
                if isinstance(img, str):
                    image_urls.add(img)

    logger.info(
        "Global crawl completed: %d sources, %d images, avg confidence %.2f",
        len(collected_sources),
        len(image_urls),
        sum(s["score"] for s in collected_sources.values()) / max(len(collected_sources), 1),
    )

    return {
        "sources": sorted(
            collected_sources.values(),
            key=lambda x: x["score"],
            reverse=True,
        ),
        "images": list(image_urls),
    }
