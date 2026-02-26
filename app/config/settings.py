class Settings:
    TAVILY_API_KEY: str
    OPENAI_API_KEY: str
    MODEL_NAME: str
    MAX_RESULTS: int

    def __init__(self):
        import os
        from dotenv import load_dotenv

        load_dotenv()

        self.TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
        self.OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
        self.MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")
        self.MAX_RESULTS = int(os.getenv("MAX_RESULTS", 10))

settings = Settings()
