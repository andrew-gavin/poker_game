from poker.card import Card
from poker.deck import Deck
from poker.game import Game
from poker.hand import Hand
from poker.player import Player

# deck = Deck()
# cards = Card.create_std_52_cards()
# deck.add_cards(cards)


# hand1 = Hand()
# hand2 = Hand()

# player1 = Player(name = "Boris", hand = hand1)
# player2 = Player(name = "Bob", hand = hand2)
# players = [player1, player2]
# game = Game(deck = deck, players = players)

# game.play()
player_names = ["Boris", "Bob"]
deck = Deck()

def setup():
    #add cards to deck
    cards = Card.create_std_52_cards()
    deck.add_cards(cards)

    #give cards to players
    players = []
    for name in player_names:
        hand = Hand()
        player = Player(name = name, hand = hand)
        players.append(player)
    return players


players = setup()
game = Game(deck = deck, players = players)
game.play()

for player in players:
    print(f"{player.name} receives a {player.hand}.")
    index, hand_name, hand_cards = player.best_hand()
    hand_card_strings = [str(cards) for cards in hand_cards]
    hand_card_strings = " and ".join(hand_card_strings)
    print(f"{player.name} has a {hand_name} with a {hand_card_strings}.")
winner = max(players)
print(f"The winner is {winner.name}")