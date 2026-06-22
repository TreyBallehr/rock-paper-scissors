# tests/test_game.py
# Unit tests for the Rock Paper Scissors game logic.

import unittest
from game import Game

class TestGame(unittest.TestCase):

    def setUp(self):
        """Create a fresh Game instance before each test."""
        self.game = Game()

    def test_tie(self):
        """Same choices should result in a tie."""
        self.assertEqual(self.game.determine_winner("Rock", "Rock"), "tie")
        self.assertEqual(self.game.determine_winner("Paper", "Paper"), "tie")
        self.assertEqual(self.game.determine_winner("Scissors", "Scissors"), "tie")

    def test_player_wins(self):
        """Player should win with the correct combinations."""
        self.assertEqual(self.game.determine_winner("Rock", "Scissors"), "player")
        self.assertEqual(self.game.determine_winner("Scissors", "Paper"), "player")
        self.assertEqual(self.game.determine_winner("Paper", "Rock"), "player")

    def test_computer_wins(self):
        """Computer should win with the correct combinations."""
        self.assertEqual(self.game.determine_winner("Scissors", "Rock"), "computer")
        self.assertEqual(self.game.determine_winner("Paper", "Scissors"), "computer")
        self.assertEqual(self.game.determine_winner("Rock", "Paper"), "computer")

    def test_valid_choice_mapping(self):
        """Short and full input strings should map to the correct choice."""
        self.assertEqual(self.game.CHOICES["r"], "Rock")
        self.assertEqual(self.game.CHOICES["rock"], "Rock")
        self.assertEqual(self.game.CHOICES["p"], "Paper")
        self.assertEqual(self.game.CHOICES["paper"], "Paper")
        self.assertEqual(self.game.CHOICES["s"], "Scissors")
        self.assertEqual(self.game.CHOICES["scissors"], "Scissors")

    def test_computer_choice_is_valid(self):
        """Computer choice should always be one of the three valid options."""
        valid_choices = {"Rock", "Paper", "Scissors"}
        for _ in range(50):
            self.assertIn(self.game.get_computer_choice(), valid_choices)

if __name__ == "__main__":
    unittest.main()
