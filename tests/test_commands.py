import argparse

import pytest

from clipy.commands.completion import run as completion_run
from clipy.commands.hello import run as hello_run
from clipy.exitcodes import ExitCode


def _make_args(**kwargs) -> argparse.Namespace:
    return argparse.Namespace(**kwargs)


class TestHello:
    def test_run_defaults_prints_world(self, capsys):
        args = _make_args(name="World")
        result = hello_run(args, {})
        assert result == ExitCode.SUCCESS
        captured = capsys.readouterr()
        assert "World" in captured.out

    def test_run_custom_name(self, capsys):
        args = _make_args(name="Alice")
        result = hello_run(args, {})
        assert result == ExitCode.SUCCESS
        captured = capsys.readouterr()
        assert "Alice" in captured.out

    def test_run_via_main(self):
        from clipy.cli import main

        result = main(["hello", "--name", "Bob"])
        assert result == ExitCode.SUCCESS


class TestCompletion:
    @pytest.mark.parametrize("shell", ["bash", "zsh", "fish"])
    def test_run_prints_instructions(self, shell, capsys):
        args = _make_args(shell=shell)
        result = completion_run(args, {})
        assert result == ExitCode.SUCCESS
        captured = capsys.readouterr()
        assert "register-python-argcomplete" in captured.out
        assert "clipy" in captured.out

    def test_bash_instructions_mention_bashrc(self, capsys):
        args = _make_args(shell="bash")
        completion_run(args, {})
        captured = capsys.readouterr()
        assert ".bashrc" in captured.out

    def test_zsh_instructions_mention_zshrc(self, capsys):
        args = _make_args(shell="zsh")
        completion_run(args, {})
        captured = capsys.readouterr()
        assert ".zshrc" in captured.out

    def test_fish_instructions_mention_config(self, capsys):
        args = _make_args(shell="fish")
        completion_run(args, {})
        captured = capsys.readouterr()
        assert "config.fish" in captured.out

    def test_run_via_main(self):
        from clipy.cli import main

        result = main(["completion", "bash"])
        assert result == ExitCode.SUCCESS
