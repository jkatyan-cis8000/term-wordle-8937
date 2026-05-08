"""Game service with business logic."""
from src.types import LetterState, GuessResult, GameState
from src.config import WORD_LENGTH


def check_guess(guess: str, solution: str) -> GuessResult:
    """Check a guess against the solution.
    
    Returns a GuessResult with color states for each letter.
    """
    results = []
    guess_upper = guess.upper()
    solution_upper = solution.upper()
    
    # Count occurrences of each letter in solution
    solution_counts = {}
    for letter in solution_upper:
        solution_counts[letter] = solution_counts.get(letter, 0) + 1
    
    # First pass: find correct letters (green)
    for i, letter in enumerate(guess_upper):
        if i < len(solution_upper) and letter == solution_upper[i]:
            results.append(LetterState.CORRECT)
            solution_counts[letter] = solution_counts.get(letter, 0) - 1
        else:
            results.append(None)  # Placeholder
    
    # Second pass: find present letters (yellow)
    for i, letter in enumerate(guess_upper):
        if results[i] is None:
            if letter in solution_counts and solution_counts[letter] > 0:
                results[i] = LetterState.PRESENT
                solution_counts[letter] -= 1
            else:
                results[i] = LetterState.ABSENT
    
    return GuessResult(
        word=guess,
        results=results,
        is_correct=guess_upper == solution_upper
    )


def update_game_state(game: GameState, guess: str, valid_words: list[str]) -> tuple[GameState, GuessResult]:
    """Update the game state with a new guess.
    
    Returns the updated game state and the guess result.
    """
    if len(game.guesses) >= game.max_guesses:
        raise ValueError("Game already ended")
    
    # Simple validation - check if guess looks like a word
    if len(guess) != WORD_LENGTH or not guess.isalpha():
        raise ValueError(f"Invalid word: {guess}")
    
    guess_result = check_guess(guess, game.solution)
    
    new_state = GameState(
        solution=game.solution,
        guesses=game.guesses + [guess],
        results=game.results + [guess_result],
        max_guesses=game.max_guesses,
        word_length=game.word_length
    )
    
    return new_state, guess_result


def is_game_over(game: GameState) -> bool:
    """Check if the game has ended (win or lose)."""
    if not game.guesses:
        return False
    return game.guesses[-1].upper() == game.solution.upper() or len(game.guesses) >= game.max_guesses


def did_player_win(game: GameState) -> bool:
    """Check if the player won."""
    if not game.guesses:
        return False
    return game.guesses[-1].upper() == game.solution.upper()
