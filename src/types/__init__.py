"""Type definitions for the Wordle game."""
from dataclasses import dataclass
from enum import Enum
from typing import List


class LetterState(Enum):
    """State of a letter in a guess."""
    CORRECT = "correct"       # Green - correct letter in correct position
    PRESENT = "present"       # Yellow - correct letter in wrong position
    ABSENT = "absent"         # Grey - letter not in word


@dataclass
class GuessResult:
    """Result of a single guess."""
    word: str
    results: List[LetterState]
    is_correct: bool


@dataclass
class GameState:
    """Current state of the game."""
    solution: str
    guesses: List[str]
    results: List[GuessResult]
    max_guesses: int = 6
    word_length: int = 5
