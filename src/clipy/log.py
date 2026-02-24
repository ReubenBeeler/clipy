import logging

from rich.logging import RichHandler


def setup_logging(verbosity: int = 0, debug: bool = False) -> None:
    """Configure root logger with RichHandler to stderr.

    verbosity > 0  → DEBUG
    verbosity == 0 → INFO (default)
    verbosity < 0  → WARNING (quiet mode)
    debug=True     → DEBUG regardless of verbosity
    """
    if debug or verbosity > 0:
        level = logging.DEBUG
    elif verbosity < 0:
        level = logging.WARNING
    else:
        level = logging.INFO

    logging.basicConfig(
        level=level,
        format="%(message)s",
        datefmt="[%X]",
        handlers=[RichHandler(rich_tracebacks=True, show_path=False)],
        force=True,
    )
