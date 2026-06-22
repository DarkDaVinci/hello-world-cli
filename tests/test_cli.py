"""Unit tests for hello_cli."""

import pytest
from hello_cli.cli import main


def test_default_greeting(capsys):
    assert main([]) == 0
    out = capsys.readouterr().out
    assert out == "Hello World\n"


def test_custom_name(capsys):
    assert main(["--name", "Alice"]) == 0
    out = capsys.readouterr().out
    assert out == "Hello Alice\n"


def test_name_with_space(capsys):
    assert main(["--name", "Bob Smith"]) == 0
    out = capsys.readouterr().out
    assert out == "Hello Bob Smith\n"


def test_help_flag():
    with pytest.raises(SystemExit) as exc_info:
        main(["--help"])
    assert exc_info.value.code == 0
