import typer
from typing import Optional
from pathlib import Path
from lib.document_processor import DocumentProcessor
from lib.console_manager import console_manager
from api.client import APIClient
from config.settings import settings

app = typer.Typer()
processor = DocumentProcessor()
api_client = APIClient()


@app.command()
def process(
    directory: str = typer.Argument(
        settings.DOCUMENTS_DIR, help="Directory containing documents"
    )
):
    """Process documents in the specified directory"""
    try:
        if not Path(directory).exists():
            console_manager.print_error(f"Directory not found: {directory}")
            raise typer.Exit(code=1)

        console_manager.print_info(f"Processing documents from: {directory}")
        processor.process_documents(directory)
        console_manager.print_success("Document processing completed")
    except Exception as e:
        console_manager.print_error(f"Error processing documents: {str(e)}")
        raise typer.Exit(code=1)


@app.command()
def search(
    query: str = typer.Argument(..., help="Search query"),
    top_k: int = typer.Option(5, help="Number of results to return"),
):
    """Search for similar documents"""
    try:
        results = processor.search_similar(query, top_k)

        console_manager.print_markdown(f"# Search Results for: '{query}'")
        for i, result in enumerate(results, 1):
            console_manager.print_markdown(f"## Result {i}")
            console_manager.print_dict(
                {
                    "File": result["metadata"]["file_name"],
                    "Distance": f"{result['distance']:.4f}",
                    "Preview": result["document"][:200] + "...",
                }
            )
    except Exception as e:
        console_manager.print_error(f"Error searching documents: {str(e)}")
        raise typer.Exit(code=1)


@app.command()
def api(
    start: bool = typer.Option(False, help="Start the API server"),
    health: bool = typer.Option(False, help="Check API health"),
):
    """Interact with the API"""
    if start:
        import uvicorn

        console_manager.print_info(
            f"Starting API server on {settings.API_HOST}:{settings.API_PORT}"
        )
        uvicorn.run(
            "api.api:app", host=settings.API_HOST, port=settings.API_PORT, reload=True
        )
    elif health:
        try:
            result = api_client.health_check()
            console_manager.print_success(f"API is {result['status']}")
        except Exception as e:
            console_manager.print_error(f"API health check failed: {str(e)}")
            raise typer.Exit(code=1)


if __name__ == "__main__":
    app()
