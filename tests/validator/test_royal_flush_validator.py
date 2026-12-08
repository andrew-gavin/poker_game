import unittest

from poker.validators import RoyalFlushValidator
from poker.card import Card

class TestRoyalFlushValidator(unittest.TestCase):
    def setUp(self):
        self.ten_of_hearts = Card(rank = "10", suit = "Hearts")
        self.jack_of_hearts = Card(rank = "Jack", suit = "Hearts")
        self.queen_of_hearts = Card(rank = "Queen", suit = "Hearts")
        self.king_of_hearts = Card(rank = "King", suit = "Hearts")
        self.ace_of_hearts = Card(rank = "Ace", suit = "Hearts")

    def test_figures_out_royal_flush_is_not_present(self):
        cards = [
            Card(rank = "9", suit = "Hearts"),
            self.ten_of_hearts,
            self.jack_of_hearts,
            self.queen_of_hearts,
            self.king_of_hearts,
            Card(rank = "Ace", suit = "Diamonds")
        ] # straight flush but not royal 

        validator = RoyalFlushValidator(cards = cards)

        self.assertEqual(
            validator.is_valid(),
            False
        )
    def test_figures_out_royal_flush_is_present(self):
        cards = [
            Card(rank = "9", suit = "Hearts"),
            self.ten_of_hearts,
            self.jack_of_hearts,
            self.queen_of_hearts,
            self.king_of_hearts,
            self.ace_of_hearts,
            Card(rank = "Ace", suit = "Diamonds")
        ] 
        
        validator = RoyalFlushValidator(cards = cards)

        self.assertEqual(
            validator.is_valid(),
            True
        )

        def test_returns_royal_flush_cards(self):
            cards = [
                Card(rank = "9", suit = "Hearts"),
                self.ten_of_hearts,
                self.jack_of_hearts,
                self.queen_of_hearts,
                self.king_of_hearts,
                self.ace_of_hearts,
                Card(rank = "Ace", suit = "Diamonds")
            ] 
            validator = RoyalFlushValidator(cards = cards)

            self.assertEqual(
                RoyalFlushValidator(cards = cards).valid_cards(),
                [
                    self.ten_of_hearts,
                    self.jack_of_hearts,
                    self.queen_of_hearts,
                    self.king_of_hearts,
                    self.ace_of_hearts,
                ]
            )