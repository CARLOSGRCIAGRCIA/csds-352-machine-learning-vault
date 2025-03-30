import re
from typing import List, Dict


class TextProcessor:
    @staticmethod
    def extract_code_blocks(text: str) -> List[str]:
        """Extrae bloques de código de documentación técnica"""
        return re.findall(r"```[\s\S]*?```", text)

    @staticmethod
    def extract_api_references(text: str) -> List[str]:
        """Identifica referencias a API en documentación técnica"""
        return re.findall(r"\b[A-Za-z0-9_]+\.[A-Za-z0-9_]+\b", text)

    @staticmethod
    def clean_technical_text(text: str) -> str:
        """Limpia texto técnico para procesamiento"""
        text = re.sub(r"\s+", " ", text)
        text = re.sub(r"\[.*?\]\(.*?\)", "", text)
        return text.strip()
