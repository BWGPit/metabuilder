import typer
from .metabuilder import get_metadata

app = typer.Typer()
app.command()(get_metadata)

if __name__ == "__main__":
    app()