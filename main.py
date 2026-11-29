from poker.card import Card
from poker.deck import Deck
from poker.hand import Hand
from poker.player import Player

deck = Deck()
cards = Card.create_std_52_cards()
deck.add_cards(cards)

#> from main import deck, cards, hand, hand2, player1, player2

hand = Hand(cards = [])
hand2 = Hand(cards = [])

player1 = Player(name = "Boris", hand = hand)
player2 = Player(name = "Bob", hand = hand2)
# players = [player1, player2]
# game = Game(deck = deck, players = players)

# game.play()