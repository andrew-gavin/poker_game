import unittest
from unittest.mock import MagicMock

from poker.game import Game

class GameTest(unittest.TestCase):

    def test_game_class_initialises(self):
        self.players = []
        game = Game(players_dict = self.players, rounds = 3)
        self.assertEqual(
            self.players,
            []
        )

    def test_can_run_round_with_players(self):
        self.players = {MagicMock():0, MagicMock():0}
        game = Game(players_dict = self.players, rounds = 3)
        game.play_game()
