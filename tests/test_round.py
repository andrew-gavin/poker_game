import unittest
from unittest.mock import MagicMock, call

from poker.round import Round
from poker.card import Card
from poker.hand import Hand
from poker.player import Player


class RoundTests(unittest.TestCase):
    def setUp(self):
        self.first_two_cards = [
            Card(rank = "Ace", suit = "Hearts"),
            Card(rank = "2", suit = "Spades")
            ]

        self.next_two_cards = [
            Card(rank = "9", suit = "Diamonds"),
            Card(rank = "4", suit = "Clubs")
            ]

        self.flop_cards = [
            Card(rank = "3", suit = "Hearts"),
            Card(rank = "5", suit = "Diamonds"),
            Card(rank = "7", suit = "Clubs")
        ]
        self.turn_card = Card(rank = "Jack", suit = "Hearts")
        self.river_card = Card(rank = "Queen", suit = "Diamonds")

        self.player1 = Player(name = "Boris", amount_they_have = 50, hand = Hand())
        self.player2 = Player(name = "Boris2", amount_they_have = 50, hand = Hand())
        self.players = [self.player1, self.player2]

    def _mock_deck(self): # helper funciton for creating mock deck for different tests
        mock_deck = MagicMock()
        mock_deck.remove_cards.side_effect = [
            self.first_two_cards,
            self.next_two_cards,
            self.flop_cards,
            [self.turn_card],
            [self.river_card]
        ]
        return mock_deck

    def test_stores_deck_and_players(self):

        deck = MagicMock()
        round = Round(
            deck = deck,
            players = self.players
        )

        self.assertEqual(
           round.deck,
            deck
        )
        self.assertEqual(
            round.players,
            self.players
        )

    def test_round_play_shuffles_deck(self):
        mock_deck = self._mock_deck()

        round = Round(
            deck = mock_deck,
            players = self.players
        )

        round.play()

        mock_deck.shuffle.assert_called_once()

    def test_deals_two_initial_cards_from_deck_to_each_player(self):

        mock_deck = self._mock_deck()

        Round_round = Round(
            deck = mock_deck,
            players = self.players
        )

        Round_round.play()

        # testing remove cards invoked twice (once for each player)
        mock_deck.remove_cards.assert_has_calls([
            call(2), call(2)
        ])
        for card in self.first_two_cards:
            self.assertIn(card, self.player1.hand.cards)
        for card in self.next_two_cards:
            self.assertIn(card, self.player2.hand.cards)

    def test_removes_player_if_unwilling_to_bet(self):
        mock_deck = self._mock_deck()

        self.player1.amount_they_have = 5

        round = Round(deck = mock_deck, players = self.players)
        round.play()

        self.assertEqual(
            round.players,
            [self.player2]
        )

    def test_deals_each_player_3flop_1turn_1river_card(self):
        mock_deck = self._mock_deck()

        round = Round(deck = mock_deck, players = self.players)
        round.play()

        mock_deck.remove_cards.assert_has_calls([call(3), call(1), call(1)])

        community_cards = self.flop_cards + [self.turn_card, self.river_card]
        for player in self.players:
            for card in community_cards:
                self.assertIn(card, player.hand.cards)

    def test_players_make_bets_when_round_plays(self):
        mock_deck = self._mock_deck()

        round = Round(deck = mock_deck, players = self.players)
        round.play()

        # the round bet is the largest wager produced 
        self.assertEqual(round.round_bet_amount, 10)
        self.assertEqual(round.players, self.players)
