"""Main entry point for Wordle game."""
import sys
from pathlib import Path

from src.types import GameState
from src.config import WORDS_FILE, MAX_GUESSES
from src.repo import get_word_list, get_daily_word, validate_word
from src.service import update_game_state, is_game_over, did_player_win
from src.ui import display_board, display_message, prompt_for_guess


def main() -> int:
    """Run the Wordle game."""
    try:
        words = get_word_list()
        solution = get_daily_word(words)
        
        game = GameState(
            solution=solution,
            guesses=[],
            max_guesses=MAX_GUESSES
        )
        
        while not is_game_over(game):
            display_board(game.guesses, [])
            
            attempt = len(game.guesses) + 1
            guess = prompt_for_guess(attempt)
            
            if not validate_word(guess, words):
                display_message("Invalid word. Please try again.")
                continue
            
            try:
                game, result = update_game_state(game, guess, words)
            except ValueError as e:
                display_message(str(e))
                continue
        
        display_board(game.guesses, [])
        
        if did_player_win(game):
            display_message("Congratulations! You won!")
        else:
            display_message(f"Game over! The word was: {solution}")
        
        return 0
        
    except Exception as e:
        display_message(f"An error occurred: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
