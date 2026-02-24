import argparse
import signal
import sys
from typing import Any

import argcomplete

from clipy import __app_name__, __version__
from clipy.commands import register_commands
from clipy.config import load_config
from clipy.exitcodes import ExitCode
from clipy.log import setup_logging


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog=__app_name__,
        description="clipy — a Python CLI starter template",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("-v", "--verbose", action="count", default=0, help="Increase verbosity")
    parser.add_argument("-q", "--quiet", action="store_true", help="Suppress non-error output")
    parser.add_argument("--debug", action="store_true", help="Enable debug logging")
    parser.add_argument(
        "--no-color",
        action="store_true",
        default=False,
        help="Disable colored output (also respects NO_COLOR env var)",
    )
    parser.add_argument(
        "--pager",
        action="store_true",
        default=False,
        help="Pipe output through a pager",
    )

    subparsers = parser.add_subparsers(dest="command", metavar="<command>")
    register_commands(subparsers)
    argcomplete.autocomplete(parser)
    return parser


def main(argv: list[str] | None = None) -> int:
    def _handle_sigint(_sig: int, _frame: Any) -> None:
        sys.exit(ExitCode.INTERRUPTED)

    signal.signal(signal.SIGINT, _handle_sigint)

    parser = build_parser()
    args = parser.parse_args(argv)

    verbosity = args.verbose - (1 if args.quiet else 0)
    setup_logging(verbosity=verbosity, debug=args.debug)

    config = load_config()

    if not hasattr(args, "func"):
        parser.print_help()
        return ExitCode.USAGE_ERROR

    return args.func(args, config)
