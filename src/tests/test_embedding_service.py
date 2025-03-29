import pytest
import numpy as np
from lib.embedding_service import EmbeddingService


def test_embed_text():
    service = EmbeddingService()
    embedding = service.embed_text("This is a test sentence.")

    assert isinstance(embedding, np.ndarray)
    assert len(embedding) > 0


def test_embed_documents():
    service = EmbeddingService()
    documents = [
        "First document",
        "Second document with more text",
        "Third and final document",
    ]

    embeddings = service.embed_documents(documents)
    assert isinstance(embeddings, np.ndarray)
    assert embeddings.shape[0] == len(documents)
