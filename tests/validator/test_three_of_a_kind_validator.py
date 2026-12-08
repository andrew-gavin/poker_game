import unittest

from poker.validators import ThreeOfAKindValidator
from poker.card import Card

class TestThreeOfAKindValidator(unittest.TestCase):
    def setUp(self):
        five_of_hearts = Card(rank = "5",  suit = "Hearts")
        self.king_of_clubs = Card(rank = "King", suit = "Clubs")
        self.king_of_diamonds = Card(rank = "King", suit = "Diamonds")
        self.king_of_hearts = Card(rank = "King",  suit = "Hearts")
        ace_of_diamonds = Card(rank = "Ace",  suit = "Diamonds")

        self.cards = [
            five_of_hearts,
            self.king_of_clubs,
            self.king_of_diamonds,
            self.king_of_hearts,
            ace_of_diamonds
        ]
    
    def test_validates_that_cards_have_exactly_three_of_same_rank(self):

        validator = ThreeOfAKindValidator(cards = self.cards)
        self.assertEqual(
            validator.is_valid(),
            True,
        )

    def test_returns_three_of_a_kind_from_cards(self):
        validator = ThreeOfAKindValidator(cards = self.cards)
        self.assertEqual(
            validator.valid_cards(),
            [
                self.king_of_clubs,
                self.king_of_diamonds,
                self.king_of_hearts
            ]
        )