import random

class Deck():
    def __init__(self):
        self.cards = []

    def __len__(self):
        return len(self.cards)

    def add_cards(self, cards):
        self.cards.extend(cards)

    def remove_cards(self, number):
        ## asking deck to accept number parameter 
        #remove that many cards
        ## always return a list
        cards_to_remove = self.cards[:number]
        del self.cards[:number]
        return cards_to_remove

        return card_list
    def shuffle(self):
        random.shuffle(self.cards)
        