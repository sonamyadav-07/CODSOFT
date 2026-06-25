"""
Rock-Paper-Scissors Game
--------------------------
A console based Rock-Paper-Scissors game against the computer,
with score tracking across multiple rounds.

Author: <sonam>
"""

import random


class RPSGame:
    """Manages game logic, choices, and score tracking."""

    CHOICES = ["rock", "paper", "scissors"]

    # Maps each choice to the choice it beats
    WINNING_RULES = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock",
    }

    def __init__(self):
        self.user_score = 0
        self.computer_score = 0
        self.rounds_played = 0

    def get_computer_choice(self):
        return random.choice(self.CHOICES)

    def decide_winner(self, user_choice, computer_choice):
        if user_choice == computer_choice:
            return "tie"
        elif self.WINNING_RULES[user_choice] == computer_choice:
            return "user"
        else:
            return "computer"

    def play_round(self, user_choice):
        computer_choice = self.get_computer_choice()
        result = self.decide_winner(user_choice, computer_choice)

        self.rounds_played += 1
        if result == "user":
            self.user_score += 1
        elif result == "computer":
            self.computer_score += 1

        return computer_choice, result

    def show_scoreboard(self):
        print("\n📊 SCOREBOARD")
        print(f"   Rounds Played : {self.rounds_played}")
        print(f"   You           : {self.user_score}")
        print(f"   Computer      : {self.computer_score}\n")


def get_valid_choice():
    while True:
        choice = input("Choose rock / paper / scissors: ").strip().lower()
        if choice in RPSGame.CHOICES:
            return choice
        print("⚠ Invalid choice. Please type rock, paper, or scissors.")


def main():
    game = RPSGame()

    print("========== ROCK · PAPER · SCISSORS ==========")
    print("Rules: Rock beats Scissors | Scissors beats Paper | Paper beats Rock\n")

    while True:
        user_choice = get_valid_choice()
        computer_choice, result = game.play_round(user_choice)

        print(f"\nYou chose      : {user_choice.capitalize()}")
        print(f"Computer chose : {computer_choice.capitalize()}")

        if result == "tie":
            print("🤝 It's a tie!")
        elif result == "user":
            print("🎉 You win this round!")
        else:
            print("💻 Computer wins this round!")

        game.show_scoreboard()

        play_again = input("Play another round? (y/n): ").strip().lower()
        if play_again != "y":
            print("\n========== FINAL RESULT ==========")
            if game.user_score > game.computer_score:
                print("🏆 Congratulations! You won overall!")
            elif game.user_score < game.computer_score:
                print("💻 Computer won overall. Better luck next time!")
            else:
                print("🤝 It's an overall tie!")
            print("Thanks for playing!\n")
            break


if __name__ == "__main__":
    main()