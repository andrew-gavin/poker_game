import unittest
from unittest.mock import MagicMock

from poker.player import Player
from poker.hand import Hand
from poker.card import Card

class PlayerTest(unittest.TestCase):
    def test_stores_names_and_money_and_cards(self):
        hand = Hand()
        player = Player(name = "Boris", amount_they_have = 100, hand = hand)
        self.assertEqual(player.name, "Boris")
        self.assertEqual(player.amount_they_have, 100)
        self.assertEqual(player.hand, hand)


    def test_figures_out_own_best_hand(self):
        mock_hand = MagicMock()
        mock_hand.best_rank.return_value = "Straight Flush"
        
        player = Player(name = "Boris", amount_they_have = 100, hand = mock_hand)

        self.assertEqual(
            player.best_hand(),
            "Straight Flush"
        )

        mock_hand.best_rank.assert_called()


    def test_passes_new_cards_to_hand(self):
        mock_hand = MagicMock()

        player = Player(name = "Harry", amount_they_have = 100, hand = mock_hand)


        cards = [
            Card(rank = "Ace", suit = "Hearts"),
            Card(rank = "2", suit = "Spades")
            ]

        player.add_cards(cards)


        mock_hand.add_cards.assert_called_once_with(cards)

    def test_decides_to_continue_or_drop_out(self):
        player = Player(name = "Boris", amount_they_have = 100, hand = Hand())
        self.assertEqual(
            player.wants_to_fold(wager_amount = 0),
            False
        )
    def test_is_sorted_by_best_hand(self):
        mockhand1 = MagicMock()
        mockhand2 = MagicMock()
        mockhand1.best_rank.return_value = (0, "Royal Flush", [])
        mockhand2.best_rank.return_value = (2, "Four of a Kind", [])


        player1 = Player(name = "Tobias", amount_they_have = 100, hand = mockhand1)
        player2 = Player(name = "Fred", amount_they_have = 100, hand = mockhand2)
        
        players =  [player1, player2]
        self.assertEqual(
            max(players),
            player1
        )

    def test_player_gains_or_loses_wager(self):
        mockhand1 = MagicMock()
        mockhand1.best_rank.return_value = (0, "Royal Flush", [])
        player1 = Player(name = "Tobias", amount_they_have = 100, hand = mockhand1)
        mockhand2 = MagicMock()
        mockhand2.best_rank.return_value = (0, "High Card", [])
        player2 = Player(name = "Connor", amount_they_have = 100, hand = mockhand1)

        player1.gain_money(money = 100)
        player2.lose_money(money = 50)

        self.assertEqual(
            player1.amount_they_have,
            200
        )
        self.assertEqual(
            player2.amount_they_have,
            50
        )

    def test_players_fold_if_they_dont_have_enough(self):
        mockhand1 = MagicMock()
        player1 = Player(name = "Tobias", amount_they_have = 10, hand = mockhand1)
        wager = 100
        self.assertEqual(
            player1.wants_to_fold(wager_amount = wager),
            True
        )