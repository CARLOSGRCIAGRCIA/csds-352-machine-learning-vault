from typing import List, Dict
import numpy as np
from lib.file_handler import FileHandler
from lib.embedding_service import EmbeddingService
from lib.storage_manager import StorageManager
from lib.console_manager import console_manager


class DocumentProcessor:
    def __init__(self):
        self.file_handler = FileHandler()
        self.embedding_service = EmbeddingService()
        self.storage_manager = StorageManager()

    def process_documents(self, directory: str) -> None:
        """Process all documents in a directory."""
        console_manager.print_info(f"Processing documents from: {directory}")

        documents = self.file_handler.process_directory(directory)
        if not documents:
            console_manager.print_error("No valid documents found to process")
            return

        console_manager.print_success(f"Found {len(documents)} documents to process")

        console_manager.print_info("Generating document embeddings...")
        texts = [doc["content"] for doc in documents]
        embeddings = self.embedding_service.embed_documents(texts)

        console_manager.print_info("Storing documents and embeddings...")
        self.storage_manager.store_embeddings(documents, embeddings)

        console_manager.print_success("Document processing completed successfully")

    def search_similar(self, query: str, top_k: int = 5) -> List[Dict]:
        """Search for documents similar to the query."""
        console_manager.print_info(
            f"Searching for similar documents to: {query[:50]}..."
        )

        query_embedding = self.embedding_service.embed_text(query)

        results = self.storage_manager.search_similar(query_embedding, top_k)

        console_manager.print_success(f"Found {len(results)} similar documents")
        return results
