from poker.card import Card
from poker.deck import Deck
from poker.round import Round
from poker.hand import Hand
from poker.player import Player
from poker.betting import Betting
from poker.game import Game


player_dict = {"Boris": 100, "Bob": 100}

game = Game(players_dict = player_dict, rounds = 3)
players, deck = game.setup()
run_game = Round(deck = deck, players = players)
run_game.play()

