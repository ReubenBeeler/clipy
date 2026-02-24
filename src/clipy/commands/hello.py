import argparse
from typing import Any

from clipy.console import print_success
from clipy.exitcodes import ExitCode


def register(subparsers: argparse._SubParsersAction) -> None:  # type: ignore[type-arg]
    parser = subparsers.add_parser("hello", help="Print a greeting")
    parser.add_argument("--name", default="World", help="Name to greet (default: World)")
    parser.set_defaults(func=run)


def run(args: argparse.Namespace, config: dict[str, Any]) -> int:
    name = args.name
    print_success(f"Hello, {name}!")
    return ExitCode.SUCCESS
