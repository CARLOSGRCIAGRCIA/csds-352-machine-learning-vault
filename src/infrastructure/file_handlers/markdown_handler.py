import frontmatter
from typing import Dict, Any
from pathlib import Path
from domain.entities import TechnicalDocument, DocumentType
from datetime import datetime
import uuid


class MarkdownHandler:
    def __init__(self, source: str = "unknown"):
        self.source = source

    def parse(self, file_path: str) -> TechnicalDocument:
        """Parse a markdown file with optional frontmatter"""
        path = Path(file_path)
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        try:
            post = frontmatter.loads(content)
            metadata = post.metadata
            content = post.content
        except:
            metadata = {}

        return TechnicalDocument(
            id=f"md-{uuid.uuid4().hex}",
            content=content,
            title=metadata.get("title", path.stem),
            file_path=str(file_path),
            document_type=DocumentType.MARKDOWN,
            last_updated=datetime.fromtimestamp(path.stat().st_mtime),
            metadata=metadata,
            version=metadata.get("version"),
            dependencies=metadata.get("dependencies", []),
            api_references=metadata.get("api_references", []),
            source=self.source,
        )
