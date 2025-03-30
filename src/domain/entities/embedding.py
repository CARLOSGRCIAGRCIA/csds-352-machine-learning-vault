from dataclasses import dataclass
import numpy as np


@dataclass
class DocumentEmbedding:
    document_id: str
    vector: np.ndarray
    model_version: str
    created_at: float
