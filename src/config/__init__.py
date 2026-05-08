"""Configuration constants for the Wordle game."""
from pathlib import Path

# Game constants
MAX_GUESSES = 6
WORD_LENGTH = 5

# File paths - words.txt is in repository root, not in src/
WORDS_FILE = Path(__file__).parent.parent / ".." / "data" / "words.txt"

# Colors (ANSI escape codes for terminal)
GREEN_BG = "\033[42m"
YELLOW_BG = "\033[43m"
GREY_BG = "\033[100m"
RESET_COLOR = "\033[0m"
