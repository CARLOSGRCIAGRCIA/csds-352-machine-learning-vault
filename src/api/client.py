import requests
from typing import List, Dict
from lib.console_manager import console_manager
from config.settings import settings


class APIClient:
    def __init__(self):
        self.base_url = f"http://{settings.API_HOST}:{settings.API_PORT}"

    def process_documents(self, directory: str) -> Dict:
        """Send request to process documents"""
        url = f"{self.base_url}/process-documents/"
        try:
            response = requests.post(url, json={"directory": directory})
            response.raise_for_status()
            return response.json()
        except Exception as e:
            console_manager.print_error(f"API request failed: {str(e)}")
            raise

    def search_similar(self, query: str, top_k: int = 5) -> List[Dict]:
        """Send request to search similar documents"""
        url = f"{self.base_url}/search-similar/"
        try:
            response = requests.post(url, json={"query": query, "top_k": top_k})
            response.raise_for_status()
            return response.json()
        except Exception as e:
            console_manager.print_error(f"API request failed: {str(e)}")
            raise

    def health_check(self) -> Dict:
        """Check API health"""
        url = f"{self.base_url}/health/"
        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            console_manager.print_error(f"Health check failed: {str(e)}")
            raise
