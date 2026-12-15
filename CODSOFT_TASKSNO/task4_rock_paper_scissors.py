"""
CodSoft Internship - Task 4: Rock-Paper-Scissors
Play multiple rounds against the computer with score tracking.
Run: python task4_rock_paper_scissors.py
"""

import random

CHOICES = ("rock", "paper", "scissors")


def get_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "tie"
    winning_pairs = {
        ("rock", "scissors"),
        ("scissors", "paper"),
        ("paper", "rock")
    }
    return "user" if (user_choice, computer_choice) in winning_pairs else "computer"


def main():
    user_score = 0
    computer_score = 0
    ties = 0

    print("\n========== ROCK - PAPER - SCISSORS ==========")
    print("Rules: Rock beats scissors, scissors beat paper, paper beats rock.")

    while True:
        user_choice = input("\nChoose rock, paper, or scissors (or q to quit): ")
        user_choice = user_choice.strip().lower()

        if user_choice in {"q", "quit", "exit"}:
            break
        if user_choice not in CHOICES:
            print("Invalid choice. Please enter rock, paper, or scissors.")
            continue

        computer_choice = random.choice(CHOICES)
        result = get_winner(user_choice, computer_choice)

        print(f"You chose:      {user_choice.title()}")
        print(f"Computer chose: {computer_choice.title()}")

        if result == "user":
            user_score += 1
            print("Result: You win this round!")
        elif result == "computer":
            computer_score += 1
            print("Result: Computer wins this round.")
        else:
            ties += 1
            print("Result: It's a tie!")

        print(
            f"Score | You: {user_score}  Computer: {computer_score}  Ties: {ties}"
        )

    print("\n--------------- FINAL SCORE ---------------")
    print(f"You: {user_score} | Computer: {computer_score} | Ties: {ties}")
    if user_score > computer_score:
        print("Overall result: You won!")
    elif computer_score > user_score:
        print("Overall result: Computer won.")
    else:
        print("Overall result: It's a draw.")
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
