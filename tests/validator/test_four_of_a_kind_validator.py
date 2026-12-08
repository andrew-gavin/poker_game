import unittest


from poker.validators import Four_of_a_Kind_Validator
from poker.card import Card

class TestFourOfAKindValidator(unittest.TestCase):
    def setUp(self):
        self.three_of_hearts = Card(rank = "3",  suit = "Hearts")
        self.three_of_clubs = Card(rank = "3", suit = "Clubs")
        self.three_of_diamonds = Card(rank = "3", suit = "Diamonds")
        self.three_of_Spades = Card(rank = "3",  suit = "Spades")

        self.cards = [
            self.three_of_clubs,
            self.three_of_diamonds,
            self.three_of_hearts,
            self.three_of_Spades,
            Card(rank = "7", suit = "Diamonds"),
            Card(rank = "9", suit = "Hearts"),
            Card(rank = "Ace", suit = "Spades")
        ]

    def test_figures_out_four_of_a_kind_is_present(self):
        validator = Four_of_a_Kind_Validator(cards = self.cards)

        self.assertEqual(
            validator.is_valid(),
            True
        )

    def test_returns_the_four_cards_with_same_rank(self):
        validator = Four_of_a_Kind_Validator(cards = self.cards)

        self.assertEqual(
            validator.valid_cards(),
            [
                self.three_of_clubs,
                self.three_of_diamonds, 
                self.three_of_hearts,  
                self.three_of_Spades 
            ]
        )
