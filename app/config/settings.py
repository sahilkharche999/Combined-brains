from typing import List


class Settings:
    TAVILY_API_KEY: str
    OPENAI_API_KEY: str

    MODEL_NAME: str = "gpt-4.1-mini"
    TEMPERATURE: float = 0.15
    TOP_P: float = 0.9

    MAX_RESULTS_PER_QUERY: int = 8

    EXCLUDE_DOMAINS: List[str] = [
        "reddit.com",
        "twitter.com",
        "facebook.com",
        "medium.com",
        "quora.com"
    ]

    def __init__(self):
        # Load environment variables
        import os
        from dotenv import load_dotenv

        load_dotenv()

        self.TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
        self.OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
        self.MODEL_NAME = os.getenv("MODEL_NAME", self.MODEL_NAME)
        self.TEMPERATURE = float(os.getenv("TEMPERATURE", self.TEMPERATURE))
        self.TOP_P = float(os.getenv("TOP_P", self.TOP_P))
        self.MAX_RESULTS_PER_QUERY = int(os.getenv("MAX_RESULTS_PER_QUERY", self.MAX_RESULTS_PER_QUERY))
        exclude_domains = os.getenv("EXCLUDE_DOMAINS")
        if exclude_domains:
            self.EXCLUDE_DOMAINS = exclude_domains.split(",")


settings = Settings()
