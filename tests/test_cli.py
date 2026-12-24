"""Tests for the command-line interface using scripted input."""

import pytest

from campus_event.cli import run


def run_with(monkeypatch: pytest.MonkeyPatch, *answers: str) -> None:
    """Run the CLI, feeding one scripted answer to each input() call."""
    replies = iter(answers)

    def fake_input(_prompt: str) -> str:
        try:
            return next(replies)
        except StopIteration:
            raise EOFError from None

    monkeypatch.setattr("builtins.input", fake_input)
    run()


def test_full_menu_flow(monkeypatch, capsys) -> None:
    run_with(monkeypatch, "1", "4", "1", "Workshop", "2", "1",
             "2", "1", "Ali", "3", "1", "Ali", "5")
    out = capsys.readouterr().out
    for text in ("No events", "Event added", "0/2 registered",
                 "Registration successful", "Registration cancelled", "Goodbye"):
        assert text in out


def test_errors_are_reported_clearly(monkeypatch, capsys) -> None:
    run_with(monkeypatch, "9", "2", "abc", "2", "7", "Ali", "5")
    out = capsys.readouterr().out
    assert "Invalid menu option" in out
    assert "Input error: Event ID must be a whole number." in out
    assert "Not found: Event ID 7 does not exist." in out


def test_closed_input_exits_cleanly(monkeypatch, capsys) -> None:
    run_with(monkeypatch)
    assert "Goodbye" in capsys.readouterr().out
