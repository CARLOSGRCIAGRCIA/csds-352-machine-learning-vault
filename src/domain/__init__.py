"""Módulo principal del dominio para gestión de documentación técnica"""

from .entities import TechnicalDocument, DocumentType
from .services import IEmbeddingService
from .repositories import IDocumentRepository, IFileStorage

__all__ = [
    "TechnicalDocument",
    "DocumentType",
    "IEmbeddingService",
    "IDocumentRepository",
    "IFileStorage",
]
