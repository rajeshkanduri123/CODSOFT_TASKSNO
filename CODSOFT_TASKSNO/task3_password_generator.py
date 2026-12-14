"""
CodSoft Internship - Task 3: Password Generator
Uses Python's secrets module for secure random password generation.
Run: python task3_password_generator.py
"""

import secrets
import string


def generate_password(length, use_lower, use_upper, use_digits, use_symbols):
    groups = []
    if use_lower:
        groups.append(string.ascii_lowercase)
    if use_upper:
        groups.append(string.ascii_uppercase)
    if use_digits:
        groups.append(string.digits)
    if use_symbols:
        groups.append("!@#$%^&*()-_=+[]{}?")

    if not groups:
        raise ValueError("Select at least one character type.")
    if length < len(groups):
        raise ValueError(
            f"Length must be at least {len(groups)} for the selected character types."
        )

    # Include at least one character from every selected group.
    password_chars = [secrets.choice(group) for group in groups]
    all_characters = "".join(groups)

    # Fill the remaining length and securely shuffle the result.
    password_chars.extend(
        secrets.choice(all_characters) for _ in range(length - len(password_chars))
    )
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def ask_yes_no(prompt, default=True):
    suffix = "[Y/n]" if default else "[y/N]"
    answer = input(f"{prompt} {suffix}: ").strip().lower()
    if not answer:
        return default
    return answer in {"y", "yes"}


def main():
    print("\n========== SECURE PASSWORD GENERATOR ==========")
    while True:
        try:
            length = int(input("Enter password length (minimum 4): ").strip())
            if length < 4:
                print("Password length must be at least 4.")
                continue
            break
        except ValueError:
            print("Please enter a whole number.")

    use_lower = ask_yes_no("Include lowercase letters?", True)
    use_upper = ask_yes_no("Include uppercase letters?", True)
    use_digits = ask_yes_no("Include numbers?", True)
    use_symbols = ask_yes_no("Include symbols?", True)

    try:
        password = generate_password(
            length, use_lower, use_upper, use_digits, use_symbols
        )
        print("\nGenerated password:")
        print(password)
        print("\nTip: Store it in a trusted password manager. Do not share it.")
    except ValueError as error:
        print(f"Could not generate password: {error}")


if __name__ == "__main__":
    main()
