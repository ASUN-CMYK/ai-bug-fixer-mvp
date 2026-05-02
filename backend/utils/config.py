import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "sk-xxx")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o")
    REPO_PATH = os.getenv("REPO_PATH", "../demo_repo")
    FEISHU_WEBHOOK = os.getenv("FEISHU_WEBHOOK", "")
    MAX_COMMITS = 10
