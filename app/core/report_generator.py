
from services.search_service import search_web
from services.llm_service import summarize_sources

def generate_report(drug_name: str) -> dict:
    query = f"{drug_name} drug research papers mechanism site:nih.gov OR site:nature.com"
    sources = search_web(query)
    report = summarize_sources(drug_name, sources)

    return {
        "drug": drug_name,
        "report": report,
        "sources": [
            {"title": s["title"], "url": s["url"]}
            for s in sources
        ]
    }
