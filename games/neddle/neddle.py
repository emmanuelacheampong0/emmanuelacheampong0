"""Neddle: a four-to-eight-letter guessing game for the terminal."""

from __future__ import annotations

import argparse
import random

WORD_LENGTH = 5
MAX_ATTEMPTS = 6
WORD_LISTS = {
    4: ("dawn", "leaf", "moon", "star", "tree", "wave"),
    5: ("apple", "bloom", "brick", "cheer", "crane", "dream", "fresh", "grape",
        "light", "ocean", "plant", "quiet", "slate", "smile", "toast", "train"),
    6: ("bright", "coding", "design", "forest", "friend", "garden", "health",
        "impact", "orange", "people", "planet", "puzzle", "wonder"),
    7: ("balance", "curious", "culture", "explore", "finance", "imagine", "insight",
        "journey", "rainbow", "playful", "product", "texture"),
    8: ("building", "computer", "creative", "friendly", "kindness", "learning",
        "movement", "research", "sunlight"),
}
WORDS = WORD_LISTS[WORD_LENGTH]
CORRECT = "correct"
PRESENT = "present"
ABSENT = "absent"
MARKS = {CORRECT: "🟩", PRESENT: "🟨", ABSENT: "⬜"}


def valid_word(word: str, length: int) -> bool:
    """Accept exactly length ASCII letters, matching the browser keyboard."""
    return len(word) == length and word.isascii() and word.isalpha()


def score_guess(guess: str, answer: str) -> list[str]:
    """Score a guess, using Wordle's two-pass rule for repeated letters."""
    guess, answer = guess.lower(), answer.lower()
    length = len(answer)
    if length not in WORD_LISTS or len(guess) != length:
        raise ValueError("Guess and answer must have the same length, from 4 to 8.")
    if not valid_word(guess, length) or not valid_word(answer, length):
        raise ValueError("Guess and answer must contain A-Z letters only.")

    feedback = [ABSENT] * length
    remaining: dict[str, int] = {}

    # Mark exact matches first, then count only answer letters still available.
    for index, letter in enumerate(answer):
        if guess[index] == letter:
            feedback[index] = CORRECT
        else:
            remaining[letter] = remaining.get(letter, 0) + 1

    # Allocate misplaced-letter matches without counting duplicates twice.
    for index, letter in enumerate(guess):
        if feedback[index] == CORRECT:
            continue
        if remaining.get(letter, 0) > 0:
            feedback[index] = PRESENT
            remaining[letter] -= 1

    return feedback


def render_feedback(guess: str, feedback: list[str]) -> str:
    """Render a guess and its feedback as compact colored-square markers."""
    return " ".join(MARKS[mark] for mark in feedback) + f"  {guess.upper()}"


def play_game(answer: str | None = None, input_fn=input, print_fn=print,
              *, word_length: int = WORD_LENGTH) -> bool:
    """Play one game. Return True for a win and False for a loss."""
    if word_length not in WORD_LISTS:
        raise ValueError("Choose a word length from 4 to 8.")
    answer = random.choice(WORD_LISTS[word_length]) if answer is None else answer.lower()
    if not valid_word(answer, word_length):
        raise ValueError(f"The answer must contain exactly {word_length} A-Z letters.")

    print_fn(f"\n  N E D D L E  /  a {word_length}-letter word game")
    print_fn(f"  Guess the word in {MAX_ATTEMPTS} tries. Green = right spot; yellow = elsewhere.")

    for attempt in range(1, MAX_ATTEMPTS + 1):
        while True:
            guess = input_fn(f"\n  Guess {attempt}/{MAX_ATTEMPTS}: ").strip().lower()
            if valid_word(guess, word_length):
                break
            print_fn(f"  Enter exactly {word_length} letters (A-Z).")

        feedback = score_guess(guess, answer)
        print_fn("  " + render_feedback(guess, feedback))

        if guess == answer:
            print_fn(f"  Nice solve — you found it in {attempt} {'guess' if attempt == 1 else 'guesses'}! ✨")
            return True

    print_fn(f"\n  Out of guesses. The word was {answer.upper()}.")
    return False


def main() -> None:
    """Run games until the player opts out of replaying."""
    parser = argparse.ArgumentParser(description="Guess a hidden word in six tries.")
    parser.add_argument("--length", type=int, choices=sorted(WORD_LISTS), default=WORD_LENGTH,
                        help="number of letters in the word (default: 5)")
    args = parser.parse_args()
    print("\n  Neddle / Type Ctrl+C to leave.\n")
    while True:
        play_game(word_length=args.length)
        again = input("\n  Play again? [y/n]: ").strip().lower()
        if again not in ("y", "yes"):
            print("\n  Thanks for playing Neddle.\n")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n  Thanks for playing Neddle.\n")

