import pytest
from src.logic import evaluate_guess
from src.colors import GREEN, YELLOW, GRAY

def test_all_green():
    secret = "casa"
    guess = "casa"
    result = evaluate_guess(secret, guess)

    assert all(color == GREEN for (_, color) in result)


def test_all_gray():
    secret = "casa"
    guess = "tubo"
    result = evaluate_guess(secret, guess)

    assert all(color == GRAY for (_, color) in result)


def test_yellow_positions():
    secret = "casa"
    guess = "asac"  # todas están, pero malas posiciones

    result = evaluate_guess(secret, guess)
    colors = [color for (_, color) in result]

    assert colors == [YELLOW, YELLOW, YELLOW, YELLOW]


def test_mixed_colors():
    secret = "gato"
    guess = "toga"

    result = evaluate_guess(secret, guess)
    colors = [c for (_, c) in result]

    # 't' está en otra posición → YELLOW
    # 'o' también → YELLOW
    # 'g' también → YELLOW
    # 'a' también → YELLOW
    assert colors == [YELLOW, YELLOW, YELLOW, YELLOW]
