import unittest
from unittest.mock import MagicMock
from poker.player import Player
from poker.hand import Hand
from poker.card import Card
from poker.betting import Betting

class BettingTest(unittest.TestCase):
    def setUp(self):
        royal_flush = [
            Card(rank = "2", suit = "Clubs"),
            Card(rank = "3", suit = "Hearts"),
            Card(rank = "10", suit = "Clubs"),
            Card(rank = "Jack", suit = "Clubs"),
            Card(rank = "Queen", suit = "Clubs"),
            Card(rank = "King", suit = "Clubs"),
            Card(rank = "Ace", suit = "Clubs")
        ]
        high_card = [
            Card(rank = "2", suit = "Clubs"),
            Card(rank = "4", suit = "Diamonds"),
            Card(rank = "5", suit = "Hearts"),
            Card(rank = "7", suit = "Clubs"),
            Card(rank = "10", suit = "Spades"),
            Card(rank = "Queen", suit = "Spades"),
            Card(rank = "King", suit = "Diamonds")
        ]
        rf_hand = Hand()
        hc_hand = Hand()
        rf_hand.add_cards(cards = royal_flush)
        hc_hand.add_cards(cards = high_card)
        self.player1 = Player(name = "Boris", amount_they_have = 100, hand = rf_hand)
        self.player2 = Player(name = "Dorothy", amount_they_have = 100, hand = hc_hand)
        self.player3 = Player(name = "Timothy", amount_they_have = 150, hand = hc_hand)
    
    def test_amount_to_wager_returns_highest_wager_value(self):

        players = [self.player1, self.player2]
        betting_obj = Betting(players = players) 

        self.assertEqual(
            betting_obj.amount_to_wager(),
            100
        )


    def test_players_gain_or_lose_money_depending_on_cards(self):
        players = [self.player1, self.player2, self.player3]
        betting_obj = Betting(players = players) 
        round_bet = betting_obj.amount_to_wager()
        betting_obj.player_bets_or_folds(round_bet= round_bet)
        betting_obj.players_win_or_lose_wagers(round_bet = round_bet)
        
        self.assertEqual(
            self.player1.amount_they_have,
            300
        )
        self.assertEqual(
            self.player2.amount_they_have,
            0
        )
        self.assertEqual(
            self.player3.amount_they_have,
            50
        )

    def test_is_pot_defined(self):
        players = [self.player1, self.player2, self.player3]
        betting_obj = Betting(players = players)
        self.assertEqual(
            betting_obj.pot,
            0
        )

    def test_amount_to_wager_changes_with_new_higher_wager_amounts(self):
        players = [self.player1, self.player2, self.player3]
        betting_obj = Betting(players = players) 
        wager = 50
        new_wager = betting_obj.amount_to_wager(current_wager = wager)
        self.assertEqual(
            new_wager,
            100
        )


  
        

