from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List
from lib.console_manager import console_manager
from config.settings import settings


class EmbeddingService:
    def __init__(self):
        console_manager.print_info(
            f"Loading embedding model: {settings.EMBEDDING_MODEL}"
        )
        self.model = SentenceTransformer(settings.EMBEDDING_MODEL)
        console_manager.print_success("Embedding model loaded successfully")

    def embed_text(self, text: str) -> np.ndarray:
        """Embed a single text string."""
        return self.model.encode(text)

    def embed_documents(self, documents: List[str], batch_size: int = 32) -> np.ndarray:
        """Embed a list of documents."""
        return self.model.encode(
            documents, batch_size=batch_size, show_progress_bar=True
        )
