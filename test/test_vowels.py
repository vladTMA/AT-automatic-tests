# test/test_vowels.py
import pytest


@pytest.mark.parametrize(
    "text, expected",
    [
        ("аеёиоуыэюя", 10),
        ("бвгджзйклмнпрстфхцчшщ", 0),
        ("Привет мир", 3),
        ("МАМА", 2),
        ("Тест! 123", 1),
    ]
)

def test_count_vowels(cv, text, expected):
    assert cv(text) == expected



