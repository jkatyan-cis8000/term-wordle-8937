"""Utility functions."""
from pathlib import Path


def load_words_from_file(filepath: Path) -> list[str]:
    """Load words from a text file, one word per line."""
    if not filepath.exists():
        return []
    
    with open(filepath, 'r') as f:
        return [line.strip() for line in f if line.strip()]
