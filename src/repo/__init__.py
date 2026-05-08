"""Word repository for loading word lists."""
from src.config import WORDS_FILE
from src.utils import load_words_from_file


def get_word_list() -> list[str]:
    """Load the list of valid words from file."""
    words = load_words_from_file(WORDS_FILE)
    if not words:
        raise RuntimeError("No words found in word list")
    return words


def get_daily_word(words: list[str]) -> str:
    """Select a random word as the daily solution."""
    import random
    return random.choice(words).strip().upper()


def validate_word(word: str, valid_words: list[str]) -> bool:
    """Check if a word exists in the valid words list."""
    return word.upper() in valid_words
