import unittest

from poker.card import Card
from poker.validators import TwoPairValidator

class TwoPairValidatorTest(unittest.TestCase):
    def tests_that_cards_have_at_least_two_pairs_of_same_rank(self):
        cards = [
            Card(rank = "5",  suit = "Clubs"),
            Card(rank = "King",  suit = "Diamonds"),
            Card(rank = "King",  suit = "Hearts"),            
            Card(rank = "Ace", suit = "Clubs"),
            Card(rank = "Ace", suit = "Spades")
        ]
        validator = TwoPairValidator(cards = cards)

        self.assertEqual(
            validator.is_valid(),   
            True
        )

    def tests_returns_collection_of_cards_that_have_pairs(self):

            Card(rank = "5",  suit = "Clubs"),
            Card(rank = "King",  suit = "Diamonds"),
            Card(rank = "King",  suit = "Hearts"),            
            Card(rank = "Ace", suit = "Clubs"),
            Card(rank = "Ace", suit = "Spades")