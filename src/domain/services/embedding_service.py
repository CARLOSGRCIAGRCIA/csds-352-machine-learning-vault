from abc import ABC, abstractmethod
import numpy as np
from typing import List
from domain.entities import TechnicalDocument


class IEmbeddingService(ABC):
    @abstractmethod
    def generate_embedding(self, text: str) -> np.ndarray:
        pass

    @abstractmethod
    def generate_document_embedding(self, document: TechnicalDocument) -> np.ndarray:
        pass

    @abstractmethod
    def generate_batch_embeddings(self, texts: List[str]) -> List[np.ndarray]:
        pass


class SentenceTransformerEmbeddingService(IEmbeddingService):
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        from sentence_transformers import SentenceTransformer

        self.model = SentenceTransformer(model_name)

    def generate_embedding(self, text: str) -> np.ndarray:
        return self.model.encode(text, convert_to_numpy=True)

    def generate_document_embedding(self, document: TechnicalDocument) -> np.ndarray:
        context = document.get_technical_context()
        return self.generate_embedding(context)

    def generate_batch_embeddings(self, texts: List[str]) -> List[np.ndarray]:
        return self.model.encode(
            texts, batch_size=32, show_progress_bar=False, convert_to_numpy=True
        )
