import pytest
from pathlib import Path
from lib.document_processor import DocumentProcessor
from config.settings import settings
import shutil
import os


@pytest.fixture
def sample_documents_dir(tmp_path):
    # Crear archivo de texto válido
    text_file = tmp_path / "sample.txt"
    text_file.write_text("This is a sample text document.")

    # Crear PDF válido (necesitamos un PDF real para pruebas)
    pdf_file = tmp_path / "sample.pdf"

    # Crear un PDF mínimo válido (encabezado básico)
    pdf_content = b"%PDF-1.4\n1 0 obj\n<<>>\nendobj\nxref\n0 2\n0000000000 65535 f\n0000000010 00000 n\ntrailer\n<< /Size 2 /Root 1 0 R >>\nstartxref\n20\n%%EOF"
    pdf_file.write_bytes(pdf_content)

    return str(tmp_path)


@pytest.fixture
def chroma_test_db(tmp_path):
    """Fixture para crear una base de datos Chroma temporal"""
    db_path = tmp_path / "test_chroma_db"
    os.makedirs(db_path, exist_ok=True)

    # Configuración temporal para tests
    original_db_path = settings.CHROMA_DB_PATH
    settings.CHROMA_DB_PATH = str(db_path)

    yield

    # Limpieza y restauración
    settings.CHROMA_DB_PATH = original_db_path
    shutil.rmtree(db_path, ignore_errors=True)


def test_process_documents(sample_documents_dir, chroma_test_db):
    processor = DocumentProcessor()
    processor.process_documents(sample_documents_dir)

    # Verificación básica - debería haber procesado al menos el archivo txt
    results = processor.search_similar("sample document")
    assert len(results) > 0
    assert "sample" in results[0]["document"].lower()


def test_search_similar(sample_documents_dir, chroma_test_db):
    processor = DocumentProcessor()
    processor.process_documents(sample_documents_dir)

    # Búsqueda específica
    results = processor.search_similar("text document", top_k=1)
    assert len(results) >= 1  # Puede encontrar el txt o el pdf
    assert any("text" in res["document"].lower() for res in results)
