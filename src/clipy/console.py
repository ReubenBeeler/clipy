import pydoc

from rich.console import Console

_console = Console()
_err_console = Console(stderr=True)


def print_success(message: str) -> None:
    _console.print(f"[bold green]✓[/bold green] {message}")


def print_error(message: str) -> None:
    _err_console.print(f"[bold red]✗[/bold red] {message}")


def print_info(message: str) -> None:
    _console.print(f"[bold blue]ℹ[/bold blue] {message}")


def print_warning(message: str) -> None:
    _err_console.print(f"[bold yellow]⚠[/bold yellow] {message}")


def pager(text: str) -> None:
    """Display text in a pager (like less)."""
    pydoc.pager(text)
