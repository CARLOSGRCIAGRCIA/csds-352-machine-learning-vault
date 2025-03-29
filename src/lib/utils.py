import numpy as np
from typing import List, Dict, Any


def batch_generator(data: List[Any], batch_size: int):
    """Generate batches from data"""
    for i in range(0, len(data), batch_size):
        yield data[i : i + batch_size]


def normalize_embeddings(embeddings: np.ndarray) -> np.ndarray:
    """Normalize embeddings to unit length"""
    norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
    return embeddings / norms


def dict_to_markdown(data: Dict[str, Any], title: str = "") -> str:
    """Convert dictionary to markdown format"""
    markdown = f"## {title}\n\n" if title else ""
    markdown += "| Key | Value |\n| --- | ----- |\n"
    for key, value in data.items():
        markdown += f"| {key} | {value} |\n"
    return markdown
