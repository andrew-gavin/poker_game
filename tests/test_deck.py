import unittest
from poker.card import Card
from poker.deck import Deck

class DeckTest(unittest.TestCase):
    def test_stored_no_cards_at_start(self):
        deck = Deck()
        self.assertEqual(
            deck.cards,
            []
        )

    def tests_adds_cards_to_collection(self):
        card = Card(rank = "Ace", suit = "Spades")
        deck = Deck()
        deck.add_cards([card])

        self.assertEqual(
            deck.cards,
            [card]
        )    