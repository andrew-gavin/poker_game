import unittest

from poker.validators import FullHouseValidator
from poker.card import Card

class TestFullHouseValidator(unittest.TestCase):
    def setUp(self):
        self.three_of_hearts = Card(rank = "3",  suit = "Hearts")
        self.three_of_clubs = Card(rank = "3", suit = "Clubs")
        self.three_of_diamonds = Card(rank = "3", suit = "Diamonds")
        self.king_of_hearts = Card(rank = "King",  suit = "Hearts")
        self.king_of_diamonds = Card(rank = "King",  suit = "Diamonds")

        self.cards = [
            self.three_of_clubs,
            self.three_of_diamonds,
            self.three_of_hearts,
            Card(rank = "5", suit = "Diamonds"),
            self.king_of_diamonds,
            self.king_of_hearts,
            Card(rank = "Ace", suit = "Spades")
        ]

    def test_figures_out_full_house_is_best_rank(self):
        cards = self.cards
        validator = FullHouseValidator(cards = self.cards)
    
        self.assertEqual(
            validator.is_valid(),
            True
         )

    def test_returns_collections_of_two_cards_of_same_rank_and_three_cards_of_same_rank(self):
        validator = FullHouseValidator(cards = self.cards)

        self.assertEqual(
            validator.valid_cards(),
            [
                self.three_of_clubs,
                self.three_of_diamonds,
                self.three_of_hearts,
                self.king_of_diamonds,
                self.king_of_hearts
            ]
        )
