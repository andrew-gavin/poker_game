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
        self.players = players

    def amount_to_wager(self):
        wagers = {}
        for player in self.players:
            best_hand_name = player.best_hand()[1]
            wagers[player.name] = self.wager_amounts_depending_on_hand[best_hand_name]
        return wagers

    def round_bet_amount(self, wagers):
        return (max(wagers.values()))

    def players_win_or_lose_wagers(self, bet):
        winnings = 0
        winner = self._finds_winner()
        for player in self.players:
            if player.name != winner:
                wager_amount = bet
                player.lose_money(wager_amount)
                winnings += wager_amount # win the bets of EVERY player 
        for player in self.players:
            if player.name == winner:
                player.gain_money(winnings)

    def _finds_winner(self):
        winner = max(self.players)
        return winner.name
                