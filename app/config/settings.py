
from pydantic import BaseSettings

class Settings(BaseSettings):
    TAVILY_API_KEY: str
    OPENAI_API_KEY: str
    MODEL_NAME: str = "gpt-4o-mini"
    MAX_RESULTS: int = 10

    class Config:
        env_file = ".env"

settings = Settings()
