import os
from pathlib import Path
from typing import List, Union
from pypdf import PdfReader
from tqdm import tqdm
from lib.console_manager import console_manager


class FileHandler:
    @staticmethod
    def read_text_file(file_path: str) -> str:
        """Read content from a text file."""
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                return file.read()
        except Exception as e:
            console_manager.print_error(f"Error reading file {file_path}: {str(e)}")
            raise

    @staticmethod
    def read_pdf_file(file_path: str) -> str:
        """Read content from a PDF file."""
        try:
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            console_manager.print_error(f"Error reading PDF {file_path}: {str(e)}")
            raise

    @staticmethod
    def get_files_from_directory(
        directory: str, extensions: List[str] = None
    ) -> List[str]:
        """Get all files from a directory with specified extensions."""
        if extensions is None:
            extensions = [".txt", ".pdf"]

        files = []
        for root, _, filenames in os.walk(directory):
            for filename in filenames:
                if any(filename.lower().endswith(ext) for ext in extensions):
                    files.append(os.path.join(root, filename))
        return files

    @staticmethod
    def process_directory(directory: str) -> List[dict]:
        """Process all files in a directory and return their contents."""
        files = FileHandler.get_files_from_directory(directory)
        documents = []

        for file_path in tqdm(files, desc="Processing files"):
            try:
                if file_path.lower().endswith(".pdf"):
                    content = FileHandler.read_pdf_file(file_path)
                else:
                    content = FileHandler.read_text_file(file_path)

                documents.append(
                    {
                        "file_path": file_path,
                        "content": content,
                        "file_name": os.path.basename(file_path),
                    }
                )
            except Exception as e:
                console_manager.print_error(
                    f"Skipping file {file_path} due to error: {str(e)}"
                )
                continue

        return documents
