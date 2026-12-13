from poker.card import Card
from poker.deck import Deck
from poker.round import Round
from poker.hand import Hand
from poker.player import Player
from poker.betting import Betting


player_dict = {"Boris": 100, "Bob": 100}
deck = Deck()

def setup():
    #add cards to deck
    cards = Card.create_std_52_cards()
    deck.add_cards(cards)

    #give cards to players
    players = []
    for name, amount_they_have in player_dict.items():
        hand = Hand()
        player = Player(name = name, amount_they_have = amount_they_have, hand = hand)
        players.append(player)
    return players


players = setup()
game = Round(deck = deck, players = players)
game.play()

bets = Betting(players)
wagers = bets.amount_to_wager()
round_bet = bets.round_bet_amount(wagers = wagers)
for player in players:
    print(f"{player.name} receives a {player.hand}.")
    index, hand_name, hand_cards = player.best_hand()
    hand_card_strings = [str(cards) for cards in hand_cards]
    hand_card_strings = " and ".join(hand_card_strings)
    print(f"{player.name} has a {hand_name} with a {hand_card_strings}.")
    wager = wagers[player.name]
    print(f"{player.name} has {player.amount_they_have}")
    print(f"{player.name} bets {wager}")
    bets.players_win_or_lose_wagers(round_bet)

for name, wager in wagers.items():
    print(f"{name} bets {wager}")
winner = max(players)
print(f"The winner is {winner.name}")