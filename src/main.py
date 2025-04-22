from interfaces.cli.main import app as cli_app
from interfaces.web.fastapi_app import create_app
import typer

web_app = create_app()

if __name__ == "__main__":
    cli_app()
