from poker.card import Card
from poker.deck import Deck
from poker.game import Game
from poker.hand import Hand
from poker.player import Player

deck = Deck()
cards = Card.create_std_52_cards()
deck.add_cards(cards)

#> from main import deck, cards, hand, hand2, player1, player2

hand1 = Hand()
hand2 = Hand()

player1 = Player(name = "Boris", hand = hand1)
player2 = Player(name = "Bob", hand = hand2)
players = [player1, player2]
game = Game(deck = deck, players = players)

game.play()

# from main import deck, cards, game, hand1, hand2, player1, player2