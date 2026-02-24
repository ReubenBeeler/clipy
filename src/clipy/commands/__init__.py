import argparse

from clipy.commands import completion, hello


def register_commands(subparsers: argparse._SubParsersAction) -> None:  # type: ignore[type-arg]
    """Register all subcommands. Import order = help text order."""
    hello.register(subparsers)
    completion.register(subparsers)
