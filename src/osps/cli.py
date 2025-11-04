from __future__ import annotations
import json
from pathlib import Path
import typer
from rich.console import Console
from rich.table import Table

from .config import AppConfig
from .logging_setup import setup_logging

app = typer.Typer(add_completion=False)
console = Console()

CONFIG_PATH = typer.Option("config.json", "--config", "-c", help="Path to config file")

def load_config(path: str) -> AppConfig:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return AppConfig.model_validate(data)

@app.callback()
def main(ctx: typer.Context) -> None:
    """OpenSharePointSync CLI — spec-first baseline."""
    setup_logging()

@app.command()
def settings(config: str = CONFIG_PATH) -> None:
    """Validate and pretty-print config."""
    cfg = load_config(config)
    console.print("[bold green]Config OK[/bold green]")
    console.print_json(data=json.loads(cfg.model_dump_json(indent=2)))

@app.command()
def discover(config: str = CONFIG_PATH) -> None:
    """Discover sites and libraries (placeholder)."""
    _cfg = load_config(config)
    table = Table(title="Discovery (placeholder)")
    table.add_column("Site")
    table.add_column("Library")
    console.print(table)

@app.command()
def map_preview(config: str = CONFIG_PATH) -> None:
    """Preview mappings (placeholder)."""
    _cfg = load_config(config)
    console.print("[yellow]Mapping preview not implemented yet (spec baseline).[/yellow]")

@app.command()
def syno_create(config: str = CONFIG_PATH) -> None:
    """Create Synology shared folders (placeholder)."""
    _cfg = load_config(config)
    console.print("[yellow]Synology folder creation not implemented yet (spec baseline).[/yellow]")

@app.command()
def sync_now(config: str = CONFIG_PATH, dry_run: bool = typer.Option(True, help="Dry-run")) -> None:
    """Run sync (placeholder)."""
    _cfg = load_config(config)
    console.print(f"[yellow]Sync not implemented yet (dry_run={dry_run}).[/yellow]")

if __name__ == "__main__":
    app()
