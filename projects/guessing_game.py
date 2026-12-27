"""Number-guessing game without stakes, with difficulty and clean replay."""

import random

DIFFICULTIES = {"easy": 25, "medium": 50, "hard": 100}


def play_game(max_number: int, attempts: int = 10, *, rng=None, read=input, write=print) -> bool:
    """Return whether the player guessed correctly; invalid input costs no attempt."""
    if max_number < 1 or attempts < 1:
        raise ValueError("Range and attempts must be positive")
    rng = rng if rng is not None else random.Random()
    target = rng.randint(1, max_number)
    for used in range(1, attempts + 1):
        while True:
            try:
                guess = int(read(f"Guess a number between 1 and {max_number}: "))
            except ValueError:
                write("Enter a whole number.")
                continue
            if not 1 <= guess <= max_number:
                write("Guess is outside the allowed range.")
                continue
            break
        if guess == target:
            write(f"Correct! You guessed in {used} attempt(s).")
            return True
        if used < attempts:
            write(f"Too {'low' if guess < target else 'high'}. {attempts - used} attempt(s) left.")
    write(f"No attempts left. The number was {target}.")
    return False


def main() -> None:
    print("Number guessing game (type exit to quit at the menu)")
    try:
        while True:
            choice = input("Difficulty [easy/medium/hard/exit]: ").strip().lower()
            if choice == "exit":
                return
            if choice not in DIFFICULTIES:
                print("Please select a listed difficulty.")
                continue
            play_game(DIFFICULTIES[choice])
            if input("Play again? [yes/no]: ").strip().lower() != "yes":
                return
    except (EOFError, KeyboardInterrupt):
        print("\nGame closed.")


if __name__ == "__main__":
    main()
