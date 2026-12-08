"""
Random Password Generator (Beginner Tier)
OIBSIP - Python Programming Task 3
"""

import random
import string


def ask_length():
    """Ask for a valid password length (minimum 8)."""
    while True:
        value = input("Enter password length (minimum 8): ").strip()
        if not value.isdigit():
            print("  Error: please enter a whole number.")
            continue
        length = int(value)
        if length < 8:
            print("  Error: length must be at least 8.")
            continue
        return length


def ask_yes_no(question):
    """Return True for yes, False for no."""
    while True:
        answer = input(question + " (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Please type y or n.")


def ask_character_sets():
    """Ask which character types to include (at least 2 required)."""
    options = [
        ("Uppercase letters", string.ascii_uppercase),
        ("Lowercase letters", string.ascii_lowercase),
        ("Numbers", string.digits),
        ("Symbols", string.punctuation),
    ]
    while True:
        chosen = []
        for name, chars in options:
            if ask_yes_no(f"Include {name}?"):
                chosen.append(chars)
        if len(chosen) >= 2:
            return chosen
        print("  Error: select at least 2 character types. Try again.\n")


def generate_password(length, charsets):
    """Build a password containing at least one char from every chosen set."""
    # Guarantee one character from each selected type
    password = [random.choice(chars) for chars in charsets]

    # Fill the remaining length from the combined pool
    pool = "".join(charsets)
    password += [random.choice(pool) for _ in range(length - len(password))]

    # Shuffle so the guaranteed characters are not always at the start
    random.shuffle(password)
    return "".join(password)


def main():
    print("=" * 40)
    print("   RANDOM PASSWORD GENERATOR")
    print("=" * 40)

    while True:
        length = ask_length()
        charsets = ask_character_sets()
        password = generate_password(length, charsets)

        print("\nYour password:", password, "\n")

        if not ask_yes_no("Generate another password?"):
            print("Goodbye! Stay secure.")
            break
        print()


if __name__ == "__main__":
    main()