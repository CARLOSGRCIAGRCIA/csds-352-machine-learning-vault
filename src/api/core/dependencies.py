from typing import Generator
from infrastructure.persistence import ChromaDocumentRepository
from domain.services import SentenceTransformerEmbeddingService
from api.core.config import settings


def get_db() -> Generator:
    db = ChromaDocumentRepository(settings.CHROMA_DB_PATH)
    try:
        yield db
    finally:
        pass


def get_embedding_service() -> Generator:
    service = SentenceTransformerEmbeddingService(settings.EMBEDDING_MODEL)
    try:
        yield service
    finally:
        pass
