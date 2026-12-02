import unittest

from poker import hand
from poker import hand
from poker.card import Card

from poker.validators import HighCardValidator

class HighCardValidatorTest(unittest.TestCase):
    def test_validates_that_card_has_high_card(self):
        cards = [
            Card(rank = "7",  suit = "Clubs"),
            Card(rank = "Ace", suit = "Diamonds")
        ]
        validator = HighCardValidator(cards = cards)

        self.assertEqual(
            validator.is_valid(),
            True
        )

    def test_returns_high_cards_from_card_collection(self):
        ace_of_diamonds = Card(rank = "Ace", suit = "Diamonds")
        cards = [
            Card(rank = "5", suit = "Spades"),
            Card(rank = "7", suit = "Clubs"),
            Card(rank = "Jack", suit = "Hearts"),
            Card(rank = "2", suit = "Diamonds"),
            ace_of_diamonds,
        ]
        validator = HighCardValidator(cards = cards)

        self.assertEqual(
            validator.valid_cards(),
            [ace_of_diamonds]
        )