from dataclasses import dataclass
from typing import List
from domain.entities import TechnicalDocument
from domain.services import IEmbeddingService
from domain.repositories import IDocumentRepository


@dataclass
class ProcessDocumentsCommand:
    document_repository: IDocumentRepository
    embedding_service: IEmbeddingService

    def execute(self, documents: List[TechnicalDocument]) -> List[str]:
        processed_ids = []
        for doc in documents:
            try:
                embedding = self.embedding_service.generate_document_embedding(doc)
                doc_id = self.document_repository.add_document(doc, embedding)
                processed_ids.append(doc_id)
            except Exception as e:
                print(f"Failed to process document {doc.id}: {str(e)}")
                continue
        return processed_ids

    def execute_batch(
        self, documents: List[TechnicalDocument], batch_size: int = 32
    ) -> List[str]:
        processed_ids = []
        for i in range(0, len(documents), batch_size):
            batch = documents[i : i + batch_size]
            embeddings = self.embedding_service.generate_batch_embeddings(
                [doc.get_technical_context() for doc in batch]
            )
            for doc, emb in zip(batch, embeddings):
                try:
                    doc_id = self.document_repository.add_document(doc, emb)
                    processed_ids.append(doc_id)
                except Exception as e:
                    print(f"Failed to process document {doc.id}: {str(e)}")
        return processed_ids
