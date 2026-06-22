# main.py
# Entry point for the Rock Paper Scissors game.

from game import Game

def main():
    print("=" * 40)
    print("   Welcome to Rock Paper Scissors!")
    print("=" * 40)
    print("Type 'r' for Rock, 'p' for Paper, 's' for Scissors")
    print("Type 'q' to quit at any time.\n")

    game = Game()
    game.run()

if __name__ == "__main__":
    main()
