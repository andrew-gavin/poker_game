import unittest
from unittest.mock import MagicMock, call, patch

from poker.round import Round
from poker.card import Card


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
    
    
    def test_stores_deck_and_players(self):

        deck = MagicMock()
        players = [
            MagicMock(),
            MagicMock()
        ]
        round = Round(
            deck = deck,
            players = players
        )

        self.assertEqual(
           round.deck,
            deck
        )
        self.assertEqual(
            round.players,
            players
        )

    def test_round_play_shuffles_deck(self):
        mock_deck = MagicMock()
        players = [
            MagicMock(),
            MagicMock()
        ]
        for player in players:
            player.best_hand.return_value = (0, "High Card")
            player.wants_to_fold.return_value = False
        round = Round(
            deck = mock_deck,
            players = players
        )

        round.play()

        mock_deck.shuffle.assert_called_once()

    def test_deals_two_initial_cards_from_deck_to_each_player(self):



        mock_deck = MagicMock()
        mock_deck.remove_cards.side_effect = [self.first_two_cards, 
                                              self.next_two_cards, 
                                              self.flop_cards,
                                              self.turn_card,
                                              self.river_card
                                              ]

        mock_player1 = MagicMock()
        mock_player2 = MagicMock()
        mock_player1.best_hand.return_value = (0, "High Card")
        mock_player2.best_hand.return_value = (0, "High Card")
        mock_player1.wants_to_fold.return_value = False
        mock_player2.wants_to_fold.return_value = False

        players = [
            mock_player1,
            mock_player2
        ]

        Round_round = Round(
            deck = mock_deck,
            players = players
        )

        Round_round.play()

        # testing remove cards invoked twice (once for each player)
        mock_deck.remove_cards.assert_has_calls([
            call(2), call(2)
        ])

        # testing that it is calling add_cards not that it actually is 
        # thats tested in player tests
        
        mock_player1.add_cards.assert_has_calls([call(self.first_two_cards)])
        mock_player2.add_cards.assert_has_calls([call(self.next_two_cards)])

    def test_removes_player_if_unwilling_to_bet(self):
        deck = MagicMock()
        player1 = MagicMock()
        player2 = MagicMock()
        player1.wants_to_fold.return_value = True
        player2.wants_to_fold.return_value = False
        player1.best_hand.return_value = (0, "High Card")
        player2.best_hand.return_value = (0, "High Card")
        players = [player1, player2]
        round = Round(deck = deck, players = players)
        round.play()
        self.assertEqual(
            round.players, 
            [player2]
        )


    def test_deals_each_player_3flop_1turn_1river_card(self):
        player1 = MagicMock()
        player1.wants_to_fold.return_value = False
        player2 = MagicMock()
        player2.wants_to_fold.return_value = False
        player1.best_hand.return_value = (0, "High Card")
        player2.best_hand.return_value = (0, "High Card")
        players = [player1, player2]

        mock_deck = MagicMock()
        mock_deck.remove_cards.side_effect = [
            self.first_two_cards,
            self.next_two_cards,
            self.flop_cards,
            self.turn_card,
            self.river_card
        ]

        round = Round(deck = mock_deck, players = players)
        round.play()
        
        mock_deck.remove_cards.assert_has_calls([call(3), call(1), call(1)])
        
        calls = [call(self.flop_cards), 
                 call(self.turn_card), 
                 call(self.river_card)
                 ]
        for player in players:
            player.add_cards.assert_has_calls(calls)

    def test_players_make_bets_when_round_plays(self):
        player1 = MagicMock()
        player1.wants_to_fold.return_value = False
        player2 = MagicMock()
        player2.wants_to_fold.return_value = False
        player1.best_hand.return_value = (0, "High Card")
        player2.best_hand.return_value = (0, "High Card")
        players = [player1, player2]

        mock_deck = MagicMock()

        with patch("poker.round.Betting") as mock_betting:
            round = Round(deck = mock_deck, players = players)
            round.play()

        # one betting stage per deal:  cards, flop, turn, river
        self.assertEqual(mock_betting.call_count, 4)
        for betting_call in mock_betting.call_args_list:
            self.assertEqual(
                betting_call,
                call(players = players)
            )
        mock_betting.return_value.amount_to_wager.assert_called()
        mock_betting.return_value.round_bet_amount.assert_called()
