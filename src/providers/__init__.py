"""Random provider for word selection."""
from src.types import WordList


def select_random(words: WordList) -> str:
    """Select a random word from the list."""
    import random
    if not words:
        raise ValueError("Cannot select from empty list")
    return random.choice(words)
