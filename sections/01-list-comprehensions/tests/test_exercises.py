"""Tests for the list comprehension exercises in Section 01."""

import importlib.util
import pathlib


# Dynamically load the exercises module from the src directory
_SRC_PATH = pathlib.Path(__file__).resolve().parents[1] / "src" / "exercises.py"
_SPEC = importlib.util.spec_from_file_location("exercises", _SRC_PATH)
exercises = importlib.util.module_from_spec(_SPEC)  # type: ignore
assert _SPEC.loader is not None
_SPEC.loader.exec_module(exercises)  # type: ignore


def test_squares():
    assert exercises.squares() == [n * n for n in range(1, 11)]


def test_label_a():
    assert exercises.label_a() == [f"A{i}" for i in range(1, 6)]


def test_evens():
    assert exercises.evens() == [n for n in range(0, 21) if n % 2 == 0]


def test_to_fahrenheit():
    celsius = [0, 10, 20, 30]
    expected = [(c * 9 / 5) + 32 for c in celsius]
    assert exercises.to_fahrenheit(celsius) == expected


def test_divisible_by_three():
    nums = list(range(1, 10))
    expected = [n for n in nums if n % 3 == 0]
    assert exercises.divisible_by_three(nums) == expected


def test_long_words():
    words = ["apple", "banana", "cherry", "kiwi"]
    expected = [w for w in words if len(w) > 5]
    assert exercises.long_words(words) == expected


def test_even_squares():
    expected = [n * n for n in range(0, 11) if n % 2 == 0]
    assert exercises.even_squares() == expected


def test_names_c_or_d():
    names = ["Amy", "Ben", "Christopher", "Dee"]
    expected = [n for n in names if n.startswith("C") or n.startswith("D")]
    assert exercises.names_c_or_d(names) == expected


def test_combine_lists():
    colors = ["red", "blue"]
    things = ["car", "shirt"]
    expected = [f"{c} {t}" for c in colors for t in things]
    assert exercises.combine_lists(colors, things) == expected


def test_make_deck():
    suits = ["hearts", "clubs", "diamonds", "spades"]
    ranks = [str(n) for n in range(2, 11)] + ["J", "Q", "K", "A"]
    deck = exercises.make_deck(suits, ranks)
    assert len(deck) == len(suits) * len(ranks)
    # Spot check first and last cards
    assert deck[0] == f"{ranks[0]} {suits[0]}"
    assert deck[-1] == f"{ranks[-1]} {suits[-1]}"


def test_flatten_matrix():
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert exercises.flatten_matrix(matrix) == expected


def test_label_even_odd():
    expected = ["even" if n % 2 == 0 else "odd" for n in range(5)]
    assert exercises.label_even_odd() == expected


def test_all_lowercase():
    names = ["bob", "AMY", "John"]
    expected = [n.lower() for n in names]
    assert exercises.all_lowercase(names) == expected


def test_first_letters():
    words = ["apple", "pear", "peach"]
    expected = [w[0] for w in words]
    assert exercises.first_letters(words) == expected


def test_classify_nums():
    nums = [10, -3, 0, 5, -9]
    def classify(n: int) -> str:
        if n > 0:
            return "positive"
        if n < 0:
            return "negative"
        return "zero"
    expected = [classify(n) for n in nums]
    assert exercises.classify_nums(nums) == expected