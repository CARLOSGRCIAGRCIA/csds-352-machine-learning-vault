import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


class Settings:
    PROJECT_NAME = "Technical Documentation Manager"
    VERSION = "1.0.0"

    CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH", "data/tech_docs_db")
    DOCUMENTS_DIR = os.getenv("DOCUMENTS_DIR", "data/documents")

    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")

    API_HOST = os.getenv("API_HOST", "0.0.0.0")
    API_PORT = int(os.getenv("API_PORT", 8000))

    @classmethod
    def create_directories(cls):
        Path(cls.CHROMA_DB_PATH).mkdir(parents=True, exist_ok=True)
        Path(cls.DOCUMENTS_DIR).mkdir(parents=True, exist_ok=True)


settings = Settings()
settings.create_directories()
