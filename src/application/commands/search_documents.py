from dataclasses import dataclass
from typing import List, Optional
import numpy as np
from domain.entities import TechnicalDocument
from domain.services import IEmbeddingService
from domain.repositories import IDocumentRepository


@dataclass
class SearchDocumentsCommand:
    document_repository: IDocumentRepository
    embedding_service: IEmbeddingService

    def execute(self, query: str, top_k: int = 5, **filters) -> List[TechnicalDocument]:
        embedding = self.embedding_service.generate_embedding(query)
        return self.document_repository.search_similar(embedding, top_k, **filters)

    def find_by_id(self, document_id: str) -> Optional[TechnicalDocument]:
        return self.document_repository.get_by_id(document_id)
