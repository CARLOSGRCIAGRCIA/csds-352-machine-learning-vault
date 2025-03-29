import chromadb
from typing import List, Dict
import numpy as np
from lib.console_manager import console_manager
from config.settings import settings


class StorageManager:
    def __init__(self):
        try:
            self.client = chromadb.PersistentClient(
                path=settings.CHROMA_DB_PATH,
                settings=chromadb.Settings(anonymized_telemetry=False),
            )

            self.collection = self.client.get_or_create_collection(
                name="documents", metadata={"hnsw:space": "cosine"}
            )
            console_manager.print_success("Connected to ChromaDB collection")
        except Exception as e:
            console_manager.print_error(f"Error connecting to ChromaDB: {str(e)}")
            raise

    def store_embeddings(self, documents: List[Dict], embeddings: np.ndarray) -> None:
        """Store documents and their embeddings in the database."""
        try:
            embeddings_list = embeddings.tolist()

            metadatas = [
                {"file_path": doc["file_path"], "file_name": doc["file_name"]}
                for doc in documents
            ]

            ids = [f"doc_{i}" for i in range(len(documents))]

            self.collection.add(
                embeddings=embeddings_list,
                documents=[doc["content"] for doc in documents],
                metadatas=metadatas,
                ids=ids,
            )

            console_manager.print_success(
                f"Stored {len(documents)} documents successfully"
            )
        except Exception as e:
            console_manager.print_error(f"Error storing embeddings: {str(e)}")
            raise

    def search_similar(self, query_embedding: np.ndarray, top_k: int = 5) -> List[Dict]:
        """Search for similar documents based on embedding."""
        try:
            results = self.collection.query(
                query_embeddings=[query_embedding.tolist()], n_results=top_k
            )

            formatted_results = []
            for i in range(len(results["ids"][0])):
                formatted_results.append(
                    {
                        "id": results["ids"][0][i],
                        "document": results["documents"][0][i],
                        "metadata": results["metadatas"][0][i],
                        "distance": 1 - results["distances"][0][i],
                    }
                )

            return formatted_results
        except Exception as e:
            console_manager.print_error(f"Error searching similar documents: {str(e)}")
            raise
