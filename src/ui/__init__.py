"""Term UI for Wordle game."""
from typing import List

from src.types import LetterState, GuessResult
from src.config import GREEN_BG, YELLOW_BG, GREY_BG, RESET_COLOR


def color_letter(letter: str, state: LetterState) -> str:
    """Return a letter with appropriate background color."""
    if state == LetterState.CORRECT:
        return f"{GREEN_BG}{letter}{RESET_COLOR}"
    elif state == LetterState.PRESENT:
        return f"{YELLOW_BG}{letter}{RESET_COLOR}"
    else:
        return f"{GREY_BG}{letter}{RESET_COLOR}"


def format_guess_result(result: GuessResult) -> str:
    """Format a guess result for display."""
    colored_letters = [
        color_letter(letter, state) 
        for letter, state in zip(result.word, result.results)
    ]
    return "".join(colored_letters)


def display_board(guesses: List[str], results: List[GuessResult]) -> None:
    """Display the current game board."""
    # Clear previous output by printing newlines before the board
    print("\n" + "=" * 20)
    print("WORDLE")
    print("=" * 20 + "\n")
    
    for i, guess in enumerate(guesses):
        # Find the corresponding result
        result = next((r for r in results if r.word == guess), None)
        if result:
            print(f"{i + 1}. {format_guess_result(result)}")
        else:
            print(f"{i + 1}. {guess}")


def display_message(message: str) -> None:
    """Display a message to the user."""
    print(f"\n{message}")


def prompt_for_guess(attempt: int) -> str:
    """Prompt the user for a guess."""
    return input(f"\nGuess {attempt}: ").strip().lower()
