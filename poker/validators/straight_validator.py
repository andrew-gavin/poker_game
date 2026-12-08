from poker.validators import FiveCardRanksInARowValidator

class StraightValidator(FiveCardRanksInARowValidator):
    def __init__(self, cards):
        self.cards = cards
        self.name = "Straight"


    def is_valid(self) -> bool:
        return len(self._collections_of_five_cards_in_row) >= 1

    def valid_cards(self):
        return self._collections_of_five_cards_in_row[-1]
