import unittest

from poker.validators import StraightFlushValidator
from poker.card import Card

class TestStraightFlushValidator(unittest.TestCase):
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


    def test_determines_there_are_not_five_consecutaive_cards_with_same_suit(self):
        cards = [
            Card(rank = "3",  suit = "Hearts"),
            Card(rank = "4", suit = "Hearts"),
            Card(rank = "5", suit = "Hearts"),
            Card(rank = "6",  suit = "Hearts"),            
            Card(rank = "7",  suit = "Diamonds"),
            Card(rank = "King",  suit = "Hearts"),
            Card(rank = "Ace",  suit = "Diamonds")
        ] # straight and a flush but not Straight Flush

        validator = StraightFlushValidator(cards = cards)
        self.assertEqual(
             validator.is_valid(),
             False
         )

    def test_determines_there_are_five_consecutaive_cards_with_same_suit(self):
        cards = [
            Card(rank = "3",  suit = "Hearts"),
            Card(rank = "4", suit = "Hearts"),
            Card(rank = "5", suit = "Hearts"),
            Card(rank = "6",  suit = "Hearts"),            
            Card(rank = "7",  suit = "Hearts"),
            Card(rank = "King",  suit = "Hearts"),
            Card(rank = "Ace",  suit = "Diamonds")
        ] #  Straight Flush

        validator = StraightFlushValidator(cards = cards)
        self.assertEqual(
             validator.is_valid(),
             True
         )



    def test_determines_there_are_five_consecutaive_cards_with_same_suit(self):
        three = Card(rank = "3",  suit = "Hearts")
        four = Card(rank = "4", suit = "Hearts")
        five = Card(rank = "5", suit = "Hearts")
        six = Card(rank = "6",  suit = "Hearts")          
        seven = Card(rank = "7",  suit = "Hearts")
        king = Card(rank = "King",  suit = "Hearts")
        ace = Card(rank = "Ace",  suit = "Diamonds")
        cards = [
            three, four, five, six, seven, 
            king, ace
        ]

        validator = StraightFlushValidator(cards = cards)
        self.assertEqual(
             validator.valid_cards(),
             [
                 three, four, five, six, seven
             ]
         )