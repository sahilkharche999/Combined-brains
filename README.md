
# AI Drug Research Crawler Demo

## Overview
This demo application showcases an AI-powered web crawler that:
- Accepts a drug name as input
- Crawls the web using Tavily
- Extracts research papers, articles, and blogs
- Generates a structured research report using an LLM
- Provides full source traceability

Designed for demo and PoC purposes in biomedical research.

## Tech Stack
- Python 3.11
- Streamlit
- Tavily API
- OpenAI API
- Docker

## Setup

### 1. Environment Variables
Create a `.env` file in the project root:

```
TAVILY_API_KEY=your_key_here
OPENAI_API_KEY=your_key_here
```

### 2. Run Locally
```
pip install -r requirements.txt
streamlit run app/main.py
```

### 3. Run with Docker
```
docker build -t ai-crawler-demo .
docker run -p 8501:8501 --env-file .env ai-crawler-demo
```

## Notes
- This demo prioritizes explainability and traceability over speed.
- Output is fully source-backed and suitable for research exploration.
