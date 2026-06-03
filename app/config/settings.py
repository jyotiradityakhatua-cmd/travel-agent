import os
from dotenv import load_dotenv

load_dotenv()

SERP_API_KEY = os.getenv("SERP_API_KEY")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")
