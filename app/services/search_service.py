
from tavily import TavilyClient
from config.settings import settings

def search_web(query: str):
    client = TavilyClient(api_key=settings.TAVILY_API_KEY)
    response = client.search(
        query=query,
        max_results=settings.MAX_RESULTS,
        include_raw_content=True
    )
    return response["results"]
