
from poker.card import Card
from poker.hand import Hand
from poker.deck import Deck
from poker.player import Player
from poker.round import Round

class Game():
    def __init__(self, players_dict, rounds):
        self.playersdict = players_dict
        self.rounds = rounds
        self.deck = Deck()

    def setup(self):
        #add cards to deck
        
        cards = Card.create_std_52_cards()
        self.deck.add_cards(cards)

        #give cards to players
        players_objects = []
        for name, amount_they_have in self.playersdict.items():
            hand = Hand()
            player = Player(name = name, amount_they_have = amount_they_have, hand = hand)
            players_objects.append(player)
        return players_objects, self.deck # return cards and deck

    def play_game(self):
        # define a round object 
        # run a round with players
        # return a round winner
        # play as many times as specified
        # return game winner 
        for i in range(self.rounds):
            players_objects = self.setup()
            round_results = Round(deck = self.deck, 
                                players = players_objects)
        
        