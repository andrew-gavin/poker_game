class Game():

    def __init__(self, deck, players):
        self.players = players
        self.deck = deck

    def play(self):
        # shuffle the deck
        self.deck.shuffle()