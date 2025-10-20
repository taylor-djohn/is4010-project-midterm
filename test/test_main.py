import pytest
from unittest.mock import patch, Mock
from src import main

def test_play_rounds_correct_answer(monkeypatch):
    """Test play_rounds awards score and fetches joke on correct answer."""
    # Simulate user entering the correct answer, then KeyboardInterrupt to exit
    answers = ["5", "q"]  # Suppose a+b=5 for the generated problem
    input_iter = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _: next(input_iter))

    # Patch generate_problem to always return (2, 3)
    with patch("src.main.generate_problem", return_value=(2, 3)):
        # Patch API to return a known joke
        fake_api = Mock()
        fake_api.get_random_joke.return_value = "Mocked joke!"
        score = main.play_rounds(max_value=5, rounds=1, api=fake_api)
        assert score == 1
        fake_api.get_random_joke.assert_called_once()


def test_play_rounds_incorrect_answer(monkeypatch):
    """Test play_rounds does not award score on incorrect answer."""
    answers = ["7", "q"]  # Suppose a+b=5, user enters 7 (wrong)
    input_iter = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _: next(input_iter))

    with patch("src.main.generate_problem", return_value=(2, 3)):
        fake_api = Mock()
        score = main.play_rounds(max_value=5, rounds=1, api=fake_api)
        assert score == 0
        fake_api.get_random_joke.assert_not_called()


def test_play_rounds_keyboard_interrupt(monkeypatch):
    """Test play_rounds exits gracefully on KeyboardInterrupt (quit command)."""
    answers = ["q"]
    input_iter = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _: next(input_iter))

    with patch("src.main.generate_problem", return_value=(1, 1)):
        fake_api = Mock()
        score = main.play_rounds(max_value=2, rounds=1, api=fake_api)
        assert score == 0
