import unittest
from unittest.mock import MagicMock

from poker.player import Player
from poker.game import Game

class GameTest(unittest.TestCase):

    def test_game_class_initialises(self):
        players = []
        game = Game(players_dict = players, rounds = 3)
        self.assertEqual(
            players,
            []
        )

    def test_can_run_round_with_players(self):
        players = {MagicMock():0, MagicMock():0}
        game = Game(players_dict = players, rounds = 3)
        game.play_game()

    def test_game_setup_returns_player_and_deck(self): 
        players = {"boris":10}
        game = Game(players_dict = players, rounds = 3)
        players_in_game, deck = game.setup()
        self.assertEqual(
            players_in_game[0].name,
           "boris"
        ) # player name should be player object with name attribute boris
        self.assertEqual(
            len(deck),
            52
        ) # deck should be initiated with 52 cards