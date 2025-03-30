from abc import ABC, abstractmethod
from typing import List, Optional
from domain.entities import TechnicalDocument
import numpy as np


class IDocumentRepository(ABC):
    @abstractmethod
    def add_document(self, document: TechnicalDocument, embedding: np.ndarray) -> str:
        pass

    @abstractmethod
    def search_similar(
        self, embedding: np.ndarray, top_k: int = 5, **filters
    ) -> List[TechnicalDocument]:
        pass

    @abstractmethod
    def get_by_id(self, document_id: str) -> Optional[TechnicalDocument]:
        pass
