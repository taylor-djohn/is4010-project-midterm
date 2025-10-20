"""
CLI game: answer simple addition problems and receive a Chuck Norris joke on correct answers.

This module implements a command-line game where the player is asked simple addition problems.
On each correct answer, a Chuck Norris joke is fetched from the public API and displayed.
The game supports CLI options for difficulty, number of rounds, joke category, offline mode, and RNG seed.

Usage examples:
    python -m src.main --max 50 --rounds 5
    python -m src.main --no-api  # play without fetching jokes

The game loops asking addition problems until the configured rounds are exhausted or the user quits.
"""
from __future__ import annotations

import argparse
import random
from typing import Optional, Tuple

from .api import ChuckNorrisAPI


def generate_problem(max_value: int = 20) -> Tuple[int, int]:
    """
    Generate a random addition problem with two integers in [0, max_value].

    Args:
        max_value (int): Maximum value for each addend (inclusive).

    Returns:
        Tuple[int, int]: Two random integers to be added.
    """
    return random.randint(0, max_value), random.randint(0, max_value)


def prompt_integer(prompt: str) -> int:
    """
    Prompt the user for an integer input, handling quit commands.

    Args:
        prompt (str): The prompt string to display.

    Returns:
        int: The integer entered by the user.

    Raises:
        KeyboardInterrupt: If the user enters 'q', 'quit', or 'exit'.
    """
    while True:
        text = input(prompt).strip()
        if text.lower() in ("q", "quit", "exit"):
            raise KeyboardInterrupt()
        try:
            return int(text)
        except ValueError:
            print("Please enter a valid integer or 'q' to quit.")


def play_rounds(max_value: int = 20, rounds: Optional[int] = None, api: Optional[ChuckNorrisAPI] = None, category: Optional[str] = None) -> int:
    """
    Play the game for a given number of rounds, or until the user quits.

    Args:
        max_value (int): Maximum value for each addend.
        rounds (Optional[int]): Number of rounds to play (None for infinite).
        api (Optional[ChuckNorrisAPI]): API instance to fetch jokes, or None for offline mode.
        category (Optional[str]): Optional joke category for the API.

    Returns:
        int: The player's score (number of correct answers).
    """
    score = 0
    played = 0

    while rounds is None or played < rounds:
        a, b = generate_problem(max_value)
        correct = a + b
        print(f"What is {a} + {b}?")
        try:
            answer = prompt_integer("Your answer: ")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

        if answer == correct:
            score += 1
            print("Correct!")
            if api:
                try:
                    joke = api.get_random_joke(category=category) if category else api.get_random_joke()
                    print("\n--- Chuck Norris Joke ---")
                    print(joke)
                    print("-------------------------\n")
                except Exception as exc:
                    print(f"Couldn't fetch a joke: {exc}")
        else:
            print(f"Incorrect. The correct answer was {correct}.")

        played += 1

    return score


def build_parser() -> argparse.ArgumentParser:
    """
    Build and return the argument parser for the CLI.

    Returns:
        argparse.ArgumentParser: Configured parser for the CLI options.
    """
    p = argparse.ArgumentParser(description="Addition questions + Chuck Norris jokes CLI game")
    p.add_argument("--max", type=int, default=20, help="maximum value for generated addends (default: 20)")
    p.add_argument("--rounds", type=int, default=None, help="number of rounds to play (default: infinite until 'q')")
    p.add_argument("--category", type=str, default=None, help="optional joke category passed to the API")
    p.add_argument("--no-api", action="store_true", help="do not call the external API (useful offline or for tests)")
    p.add_argument("--seed", type=int, default=None, help="seed the RNG for reproducible problems")
    return p


def main(argv: Optional[list[str]] = None) -> None:
    """
    Main entrypoint for the CLI game. Parses arguments, sets up the game, and runs the loop.

    Args:
        argv (Optional[list[str]]): Optional list of CLI arguments (for testing).
    """
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.seed is not None:
        random.seed(args.seed)

    api = None if args.no_api else ChuckNorrisAPI()

    print("Welcome to the Addition + Chuck Norris Joke game!")
    print("Type 'q' or 'quit' to exit at any prompt.")

    score = play_rounds(max_value=args.max, rounds=args.rounds, api=api, category=args.category)
    print(f"You scored {score} correct answer(s). Thanks for playing!")


if __name__ == "__main__":  # pragma: no cover - simple CLI runner
    main()

import random

# --- Function to Simulate API Call ---
def get_chuck_norris_joke():
    """
    SIMULATED FUNCTION: In a real application, this would call
    the Chuck Norris Jokes API (e.g., via the requests library)
    to fetch a real joke.
    """
    # A list of simulated jokes for demonstration
    simulated_jokes = [
        "Chuck Norris can divide by zero.",
        "When Chuck Norris does push-ups, he isn't lifting himself up, he's pushing the Earth down.",
        "Chuck Norris counted to infinity. Twice.",
        "Chuck Norris doesn't wear a watch, he decides what time it is.",
        "Fear of spiders is 'Arachnophobia', fear of tight spaces is 'Claustrophobia', and fear of Chuck Norris is 'Logic'.",
    ]
    return random.choice(simulated_jokes)

# --- Function to Generate Math Problem ---
def generate_addition_problem(max_value=10):
    """
    Generates a simple addition problem.

    Returns:
        tuple: (num1, num2, correct_answer, problem_string)
    """
    num1 = random.randint(1, max_value)
    num2 = random.randint(1, max_value)
    correct_answer = num1 + num2
    problem_string = f"{num1} + {num2}"
    return num1, num2, correct_answer, problem_string

# --- Main Game Function ---
def play_game():
    """
    Runs the main game loop, presenting addition problems and
    giving a Chuck Norris joke upon correct answer.
    """
    print("🥋 Welcome to the Chuck Norris Joke Math Challenge! 🥋")
    print("Answer the simple addition problem correctly to receive a joke!")
    print("-" * 50)

    while True:
        _, _, correct_answer, problem_string = generate_addition_problem()

        # Present the question
        print(f"\nWhat is: {problem_string}?")
        
        user_input = input("Your answer (or type 'quit' to exit): ").strip()

        if user_input.lower() == 'quit':
            print("\nThanks for playing! Come back soon for more challenges.")
            break

        try:
            user_answer = int(user_input)
        except ValueError:
            print("❌ Invalid input. Please enter a number or 'quit'.")
            continue

        # Check the answer
        if user_answer == correct_answer:
            print("✅ CORRECT! You earned a Chuck Norris joke!")
            print("-" * 50)
            
            # Get and display the joke
            joke = get_chuck_norris_joke()
            print(f"**CHUCK NORRIS JOKE:** {joke}")
            
            print("-" * 50)
            print("Try the next problem!")
        else:
            print(f"❌ INCORRECT. The correct answer was {correct_answer}. Keep trying!")

# --- Project Entry Point ---
if __name__ == "__main__":
    play_game()