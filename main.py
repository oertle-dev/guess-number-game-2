import random

MENU_OPTIONS: tuple[str, ...] = ("Easy", "Medium", "Hard", "Quit")
# option number -> (low, high, max_guesses)
LEVELS: dict[int, tuple[int, int, int]] = {
    1: (1, 10, 5),
    2: (1, 50, 7),
    3: (1, 100, 8),
}

def main() -> None:
    while True:
        option: int = get_option(MENU_OPTIONS)
        match option:
            case 4:
                print("Good bye!")
                break
            case _:
                low, high, max_guesses = LEVELS[option]
                play_round(low, high, max_guesses)


def play_round(low: int, high: int, max_guesses: int) -> None:
    print(f"I picked a number between {low} and {high}. You have {max_guesses} guesses.")
    secret: int = random.randint(low, high)
    used_guesses: int = 0
    while used_guesses < max_guesses:
        guess: int = get_guess(low, high)
        used_guesses += 1

        if guess == secret:
            print(f"Correct! You got it in {used_guesses} guesses.")
            return

        remaining: int = max_guesses - used_guesses
        if remaining == 0:
            print(f"Out of guesses. The number was {secret}.")
            return

        hint: str = "Too low" if guess < secret else "Too high"
        print(f"{hint}. {remaining} guesses left.")


def get_guess(low: int, high: int) -> int:
    message_prompt: str = f"Please enter a number between {low} and {high}."
    while True:
        guess_input: str = input("Guess: ").strip()

        try:
            guess: int = int(guess_input)
        except ValueError:
            print(message_prompt)
            continue

        if guess not in range(low, high + 1):
            print(message_prompt)
            continue
        else:
            return guess


def get_option(options: tuple[str, ...]) -> int:
    option_prompt = f"Please choose 1 - {len(options)}."
    while True:
        print_options(options)
        option_input = input("Choose an option: ").strip()

        try:
            option = int(option_input)
        except ValueError:
            print(option_prompt)
            continue

        if option in range(1, len(options) + 1):
            return option
        else:
            print(option_prompt)
            continue


def print_options(options: tuple[str, ...]) -> None:
    divider: str = "-" * 10
    print(divider)
    for index, option in enumerate(options, start=1):
        print(f"{index}: {option}")
    print(divider)


if __name__ == "__main__":
    main()