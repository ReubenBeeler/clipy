# clipy — Python CLI Template

A production-quality Python CLI starter template. Clone, rename, and build your tool.

## Quickstart

```bash
python template.py init ./mynewtool
cd mynewtool && uv sync
uv run mynewtool --help
```

## Features

| Feature                   | How it works                                                             |
| ------------------------- | ------------------------------------------------------------------------ |
| Colored output            | `rich` — `print_success()`, `print_error()`, etc. in `console.py`        |
| Subcommands               | argparse + `commands/` package — add a module, call `register()`         |
| Single-command mode       | Register one command, or add args directly to the root parser in `cli.py` |
| Shell tab completion      | `argcomplete` — run `clipy completion bash\|zsh\|fish`                   |
| Structured logging        | `rich.logging.RichHandler` to stderr — controlled by `-v`/`-q`/`--debug` |
| Config file               | TOML at `~/.config/<app>/config.toml` via `config.py`                    |
| Graceful Ctrl+C           | SIGINT → exit code 130                                                   |
| `--no-color` / `NO_COLOR` | Respected everywhere; also auto-detected on non-TTY streams              |
| Pager support             | `--pager` flag (disabled by default)                                     |
| `python -m clipy`         | `__main__.py` entry point                                                |

## Renaming

> **Rule:** Python package names must be valid identifiers (no hyphens).
> Use `my_tool` for the package name and optionally `my-tool` for the binary.

```bash
python template.py rename new_name
uv sync   # rebuilds venv with new package name
```

## Project Structure

```
src/clipy/
├── __init__.py          # __version__, __app_name__
├── __main__.py          # python -m clipy
├── cli.py               # Entry point: argparse, global flags, dispatch
├── console.py           # Colored output (stdout + stderr), pager
├── exitcodes.py         # SUCCESS=0, ERROR=1, USAGE_ERROR=2, INTERRUPTED=130
├── log.py               # setup_logging() — RichHandler to stderr
├── config.py            # load_config() — TOML from XDG path
└── commands/
    ├── __init__.py      # register_commands() — add new commands here
    ├── hello.py         # Example subcommand (copy as starting point)
    └── completion.py    # Shell completion setup instructions
```

## Adding a Subcommand

1. Create `src/clipy/commands/my_cmd.py`:

```python
import argparse

def register(subparsers):
    parser = subparsers.add_parser("my-cmd", help="Does something useful")
    parser.add_argument("--flag", action="store_true")
    parser.set_defaults(func=run)

def run(args, config):
    from clipy.console import print_success
    print_success("My command ran!")
    return 0
```

2. Register it in `commands/__init__.py`:

```python
from clipy.commands import my_cmd
my_cmd.register(subparsers)
```

> **Warning:** `register()` runs on every Tab keypress during shell completion.
> Never do I/O (file reads, network calls) inside `register()`.

## Single-Command Mode

To build a tool with no subcommands, add your arguments directly to the root parser in `cli.py`:

```python
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(...)
    # global flags ...
    parser.add_argument("input", help="Input file")
    parser.set_defaults(func=my_run_function)
    argcomplete.autocomplete(parser)
    return parser
```

## Shell Tab Completion

Tab completion requires the binary on `PATH`. It does **not** work with `uv run clipy`.

```bash
# Install on PATH
uv tool install .

# Print setup instructions for your shell
clipy completion bash   # or zsh, fish

# Then follow the printed instructions
```

## Config File

```bash
# Copy the example config
cp config.example.toml ~/.config/clipy/config.toml
```

Config is loaded from `$XDG_CONFIG_HOME/clipy/config.toml`
(defaults to `~/.config/clipy/config.toml`).

## CI/CD

GitHub Actions runs on every push and pull request:

| Job         | What it does                                                          |
| ----------- | --------------------------------------------------------------------- |
| `format`    | `ruff format .` — auto-commits fixes back to the branch (`[skip ci]`) |
| `lint`      | `ruff check .`                                                        |
| `typecheck` | `basedpyright src`                                                    |
| `test`      | `pytest --cov=src --cov-fail-under=90`                                |

`lint`, `typecheck`, and `test` run in parallel after `format` completes.

## Development

**Prerequisites**

| Tool                                    | Purpose         | Install                                                     |
| --------------------------------------- | --------------- | ----------------------------------------------------------- |
| [`uv`](https://github.com/astral-sh/uv) | Package manager | `curl -LsSf https://astral.sh/uv/install.sh \| sh`          |

```bash
uv sync                          # Install all dependencies
uv run pytest -q                 # Run tests
uv run pytest --cov=src --cov-fail-under=90  # With coverage (90% threshold)
uv run ruff check .              # Lint
uv run ruff format .             # Format
uv run clipy hello               # Run example command
```
