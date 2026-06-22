# game.py
# Contains the main Game class that controls the game loop and scoring.

import random

class Game:
    """Manages the Rock Paper Scissors game loop and score tracking."""

    CHOICES = {
        "r": "Rock",
        "rock": "Rock",
        "p": "Paper",
        "paper": "Paper",
        "s": "Scissors",
        "scissors": "Scissors"
    }

    # Defines which choice beats which
    WINS_AGAINST = {
        "Rock": "Scissors",
        "Scissors": "Paper",
        "Paper": "Rock"
    }

    def __init__(self):
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        self.rounds = 0

    def get_computer_choice(self):
        """Randomly select a choice for the computer."""
        return random.choice(["Rock", "Paper", "Scissors"])

    def get_player_choice(self):
        """Prompt the player for their choice and validate input."""
        while True:
            user_input = input("Your choice: ").strip().lower()
            if user_input in ("q", "quit"):
                return None
            if user_input in self.CHOICES:
                return self.CHOICES[user_input]
            print("Invalid input. Please enter 'r', 'p', 's', or 'q' to quit.")

    def determine_winner(self, player_choice, computer_choice):
        """
        Determine the winner of a round.

        Returns:
            'player' if the player wins,
            'computer' if the computer wins,
            'tie' if it's a draw.
        """
        if player_choice == computer_choice:
            return "tie"
        elif self.WINS_AGAINST[player_choice] == computer_choice:
            return "player"
        else:
            return "computer"

    def display_round_result(self, player_choice, computer_choice, result):
        """Print the result of a single round."""
        print(f"\n  You chose   : {player_choice}")
        print(f"  Computer chose: {computer_choice}")
        print("-" * 30)
        if result == "tie":
            print("  It's a tie!")
        elif result == "player":
            print("  You win this round! \U0001f389")
        else:
            print("  Computer wins this round! \U0001f916")
        print("-" * 30)

    def display_score(self):
        """Print the current score."""
        print(f"  Score -> You: {self.player_score} | Computer: {self.computer_score} | Ties: {self.ties}")
        print()

    def display_final_score(self):
        """Print the final results when the game ends."""
        print("\n" + "=" * 40)
        print("         Game Over! Final Score")
        print("=" * 40)
        print(f"  Rounds Played : {self.rounds}")
        print(f"  Your Wins     : {self.player_score}")
        print(f"  Computer Wins : {self.computer_score}")
        print(f"  Ties          : {self.ties}")
        print("-" * 40)
        if self.player_score > self.computer_score:
            print("  Overall Winner: YOU! Congratulations! \U0001f3c6")
        elif self.computer_score > self.player_score:
            print("  Overall Winner: Computer. Better luck next time!")
        else:
            print("  Overall Result: It's a tie! Well played!")
        print("=" * 40)

    def run(self):
        """Main game loop."""
        while True:
            player_choice = self.get_player_choice()

            # Player chose to quit
            if player_choice is None:
                self.display_final_score()
                break

            computer_choice = self.get_computer_choice()
            result = self.determine_winner(player_choice, computer_choice)

            # Update scores
            self.rounds += 1
            if result == "player":
                self.player_score += 1
            elif result == "computer":
                self.computer_score += 1
            else:
                self.ties += 1

            self.display_round_result(player_choice, computer_choice, result)
            self.display_score()
