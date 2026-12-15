from poker.player import Player

class Betting():
    wager_amounts_depending_on_hand = {
        "Royal Flush":100,
        "Straight Flush":90,
        "Four of a Kind":80,
        "Full House":70,
        "Flush":60,
        "Straight":50,
        "Three of a Kind":40,
        "Two Pairs": 30,
        "Pair": 20,
        "High Card": 10, 
        "NoCard": 0
    }

    def __init__(self, players):
        self._pot = 0
        self.players = players

    @property
    def pot(self):
        return self._pot


    def amount_to_wager(self, current_wager = None):
        wagers = []
        for player in self.players:
            best_hand_name = player.best_hand()[1]
            wagers.append(self.wager_amounts_depending_on_hand[best_hand_name])
        new_wager = max(wagers)
        if current_wager is None:
            return new_wager
        else:
            return max([current_wager, new_wager])


    def players_win_or_lose_wagers(self, round_bet):
        winnings = 0
        winner = self._finds_winner()
        for player in self.players:
            if player.name != winner:
                player.lose_money(round_bet)
                self._pot += round_bet # win the bets of EVERY player 
        for player in self.players:
            if player.name == winner:
                player.gain_money(self._pot)

    def _finds_winner(self):
        winner = max(self.players)
        return winner.name
                