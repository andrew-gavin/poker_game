class Player():
    def __init__(self, name, amount_they_have, hand, wants_to_fold = False):
        self.name = name
        self.amount_they_have = amount_they_have
        self.hand = hand


    def __gt__(self, other):
        current_player_best_validator_index = self.best_hand()[0]
        other_player_best_validator_index = other.best_hand()[0]
        return current_player_best_validator_index < other_player_best_validator_index


    def best_hand(self):
        return self.hand.best_rank()

    def add_cards(self, cards):
        self.hand.add_cards(cards)

    def gain_money(self, money):
        new_amount = self.amount_they_have + money
        self.amount_they_have = new_amount
    
    def lose_money(self, money):
        new_amount = self.amount_they_have - money
        self.amount_they_have = new_amount

    def wants_to_fold(self, wager_amount):
        if wager_amount > self.amount_they_have:
            return True
        return False