import argparse
from typing import Any

from clipy.exitcodes import ExitCode

_INSTRUCTIONS: dict[str, str] = {
    "bash": """\
# Add to ~/.bashrc:
eval "$(register-python-argcomplete clipy)"
""",
    "zsh": """\
# Add to ~/.zshrc:
autoload -U bashcompinit && bashcompinit
eval "$(register-python-argcomplete clipy)"
""",
    "fish": """\
# Add to ~/.config/fish/config.fish:
register-python-argcomplete --shell fish clipy | source
""",
}


def register(subparsers: argparse._SubParsersAction) -> None:  # type: ignore[type-arg]
    parser = subparsers.add_parser("completion", help="Print shell completion setup instructions")
    parser.add_argument(
        "shell",
        choices=list(_INSTRUCTIONS),
        help="Shell to configure (bash, zsh, fish)",
    )
    parser.set_defaults(func=run)


def run(args: argparse.Namespace, config: dict[str, Any]) -> int:
    print(_INSTRUCTIONS[args.shell], end="")
    return ExitCode.SUCCESS
