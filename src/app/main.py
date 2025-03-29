from textwrap import dedent
from lib.console_manager import console_manager
from app.cli import app as cli_app
import typer


def show_welcome_message():
    welcome_message = dedent(
        """
        # Machine Learning Vault
        
        Welcome to the **machine learning** vault! This is the implementation of my
        **Capstone Project** until the fourth week.

        ## Available Functionality

        - Document processing pipeline (text and PDF)
        - Embedding generation using Sentence Transformers
        - Vector storage with ChromaDB
        - Semantic search capabilities
        - REST API interface

        ## How to use

        Use the CLI commands to interact with the system:

        ```bash
        # Process documents
        python -m app.cli process [directory]

        # Search similar documents
        python -m app.cli search "your query"

        # Start API server
        python -m app.cli api --start

        # Check API health
        python -m app.cli api --health
        ```
        """
    )
    console_manager.print_markdown(welcome_message)


def main():
    show_welcome_message()
    cli_app()


if __name__ == "__main__":
    main()
