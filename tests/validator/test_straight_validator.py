import unittest

from poker.validators import StraightValidator
from poker.card import Card

class StraightValidatorTest(unittest.TestCase):
    def setUp(self):
        two_of_hearts = Card(rank = "2",  suit = "Hearts")
        five_of_hearts = Card(rank = "5",  suit = "Hearts")
        self.six_of_clubs = Card(rank = "6", suit = "Clubs")
        self.seven_of_diamonds = Card(rank = "7", suit = "Diamonds")
        self.eight_of_hearts = Card(rank = "8",  suit = "Hearts")
        self.nine_of_diamonds = Card(rank = "9",  suit = "Diamonds")
        self.ten_of_diamonds = Card(rank = "10",  suit = "Diamonds")

        self.cards = [
            self.six_of_clubs,
            self.seven_of_diamonds,
            self.eight_of_hearts,
            self.nine_of_diamonds,
            self.ten_of_diamonds
        ]

    def test_dertermines_5_cards_in_a_row(self):
        validator = StraightValidator(cards = self.cards)
        self.assertEqual(
            validator.is_valid(),
            True
        )

    
    def test_does_not_deam_two_consecutive_cards_as_straight(self):
        c1 = Card(rank  = "2", suit = "Hearts")
        c2 = Card(rank  = "3", suit = "Hearts")
        cards = [c1,c2]

        validator = StraightValidator(cards = cards)
        self.assertEqual(
            validator.is_valid(),
            False
        )


    def test_returns_5_highest_cards_in_a_row(self):
        validator = StraightValidator(cards = self.cards)

        self.assertEqual(
            validator.valid_cards(),
            self.cards
        )
