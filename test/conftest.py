# tests/conftest.py
import pytest
from main import count_vowels

@pytest.fixture
def cv():
    return count_vowels


