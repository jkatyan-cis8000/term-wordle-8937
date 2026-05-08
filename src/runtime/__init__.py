"""Runtime layer - main entry point and game orchestration."""
import sys

from src.types import GameState
from src.config import WORDS_FILE, MAX_GUESSES, WORD_LENGTH
from src.repo import get_word_list, get_daily_word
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
            results=[],
            max_guesses=MAX_GUESSES,
            word_length=WORD_LENGTH
        )
        
        while not is_game_over(game):
            display_board(game.guesses, game.results)
            
            attempt = len(game.guesses) + 1
            guess = prompt_for_guess(attempt)
            
            if not guess.isalpha() or len(guess) != WORD_LENGTH:
                display_message(f"Please enter a valid {WORD_LENGTH}-letter word.")
                continue
            
            try:
                game, result = update_game_state(game, guess, words)
            except ValueError as e:
                display_message(str(e))
                continue
        
        display_board(game.guesses, game.results)
        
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
