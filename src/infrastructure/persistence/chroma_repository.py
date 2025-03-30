import chromadb
import numpy as np
from typing import List, Optional, Dict
from chromadb.config import Settings
from domain.entities import TechnicalDocument, DocumentType
from domain.repositories import IDocumentRepository
from datetime import datetime


class ChromaDocumentRepository(IDocumentRepository):
    def __init__(self, db_path: str, collection_name: str = "tech_docs"):
        self.client = chromadb.PersistentClient(
            path=db_path, settings=Settings(anonymized_telemetry=False)
        )
        self.collection = self.client.get_or_create_collection(
            name=collection_name, metadata={"hnsw:space": "cosine"}
        )

    def add_document(self, document: TechnicalDocument, embedding: np.ndarray) -> str:
        try:
            self.collection.add(
                ids=[document.id],
                documents=[document.content],
                metadatas=[self._create_metadata(document)],
                embeddings=[embedding.tolist()],
            )
            return document.id
        except Exception as e:
            raise RuntimeError(f"Failed to add document: {str(e)}")

    def search_similar(
        self, embedding: np.ndarray, top_k: int = 5, **filters
    ) -> List[TechnicalDocument]:
        try:
            results = self.collection.query(
                query_embeddings=[embedding.tolist()], n_results=top_k, where=filters
            )
            return self._convert_results_to_documents(results)
        except Exception as e:
            raise RuntimeError(f"Search failed: {str(e)}")

    def get_by_id(self, document_id: str) -> Optional[TechnicalDocument]:
        try:
            result = self.collection.get(ids=[document_id])
            if not result["ids"]:
                return None
            return self._convert_get_result_to_document(result)
        except Exception as e:
            raise RuntimeError(f"Failed to get document: {str(e)}")

    def _create_metadata(self, document: TechnicalDocument) -> Dict:
        return {
            "title": document.title,
            "type": document.document_type.value,
            "version": document.version or "",
            "dependencies": (
                ",".join(document.dependencies) if document.dependencies else ""
            ),
            "api_refs": (
                ",".join(document.api_references) if document.api_references else ""
            ),
            "source": document.source or "",
            "file_path": document.file_path,
            "last_updated": (
                document.last_updated.isoformat() if document.last_updated else ""
            ),
        }

    def _convert_results_to_documents(self, results: dict) -> List[TechnicalDocument]:
        documents = []
        for i in range(len(results["ids"][0])):
            metadata = results["metadatas"][0][i]
            documents.append(
                TechnicalDocument(
                    id=results["ids"][0][i],
                    content=results["documents"][0][i],
                    title=metadata["title"],
                    file_path=metadata["file_path"],
                    document_type=DocumentType(metadata["type"]),
                    last_updated=(
                        datetime.fromisoformat(metadata["last_updated"])
                        if metadata["last_updated"]
                        else None
                    ),
                    metadata=metadata,
                    version=metadata["version"] or None,
                    dependencies=(
                        metadata["dependencies"].split(",")
                        if metadata["dependencies"]
                        else None
                    ),
                    api_references=(
                        metadata["api_refs"].split(",")
                        if metadata["api_refs"]
                        else None
                    ),
                    source=metadata["source"] or None,
                )
            )
        return documents

    def _convert_get_result_to_document(self, result: dict) -> TechnicalDocument:
        metadata = result["metadatas"][0]
        return TechnicalDocument(
            id=result["ids"][0],
            content=result["documents"][0],
            title=metadata["title"],
            file_path=metadata["file_path"],
            document_type=DocumentType(metadata["type"]),
            last_updated=(
                datetime.fromisoformat(metadata["last_updated"])
                if metadata["last_updated"]
                else None
            ),
            metadata=metadata,
            version=metadata["version"] or None,
            dependencies=(
                metadata["dependencies"].split(",")
                if metadata["dependencies"]
                else None
            ),
            api_references=(
                metadata["api_refs"].split(",") if metadata["api_refs"] else None
            ),
            source=metadata["source"] or None,
        )
