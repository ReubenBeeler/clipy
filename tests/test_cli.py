import pytest

from clipy.cli import main
from clipy.exitcodes import ExitCode


def test_main_no_args_prints_help_and_returns_usage_error(capsys):
    result = main([])
    assert result == ExitCode.USAGE_ERROR
    captured = capsys.readouterr()
    assert "usage" in captured.out.lower()


def test_main_help_flag(capsys):
    with pytest.raises(SystemExit) as exc_info:
        main(["--help"])
    assert exc_info.value.code == 0
    captured = capsys.readouterr()
    assert "clipy" in captured.out


def test_main_version_flag(capsys):
    with pytest.raises(SystemExit) as exc_info:
        main(["--version"])
    assert exc_info.value.code == 0
    captured = capsys.readouterr()
    assert "0.1.0" in captured.out


def test_main_unknown_subcommand_exits_nonzero():
    with pytest.raises(SystemExit) as exc_info:
        main(["no-such-command"])
    assert exc_info.value.code != 0


def test_main_no_color_flag_accepted():
    result = main(["--no-color", "hello"])
    assert result == ExitCode.SUCCESS


def test_main_verbose_flag_accepted():
    result = main(["-v", "hello"])
    assert result == ExitCode.SUCCESS


def test_main_quiet_flag_accepted():
    result = main(["-q", "hello"])
    assert result == ExitCode.SUCCESS


def test_main_debug_flag_accepted():
    result = main(["--debug", "hello"])
    assert result == ExitCode.SUCCESS
