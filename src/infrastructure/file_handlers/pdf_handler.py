from typing import Dict
from pathlib import Path
from domain.entities import TechnicalDocument, DocumentType
from datetime import datetime
import uuid
from pypdf import PdfReader


class PDFHandler:
    def __init__(self, source: str = "unknown"):
        self.source = source

    def parse(self, file_path: str) -> TechnicalDocument:
        """Parse a PDF file"""
        path = Path(file_path)

        try:
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"

            metadata = reader.metadata or {}
            title = metadata.get("/Title", path.stem)

            return TechnicalDocument(
                id=f"pdf-{uuid.uuid4().hex}",
                content=text,
                title=title,
                file_path=str(file_path),
                document_type=DocumentType.PDF,
                last_updated=datetime.fromtimestamp(path.stat().st_mtime),
                metadata=dict(metadata),
                version=None,
                dependencies=[],
                api_references=[],
                source=self.source,
            )
        except Exception as e:
            raise ValueError(f"Failed to parse PDF: {str(e)}")
