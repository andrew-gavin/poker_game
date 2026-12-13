from poker.betting import Betting

class Round():

    def __init__(self, deck, players):
        self.players = players
        self.deck = deck

    def play(self):
        # use internal functions
        self._shuffle_deck()

        self._deal_initial_two_cards_cards_to_each_player()
        self._make_bets()

        self._deal_flop_cards()
        self._make_bets()
        
        self._deal_turn_card()
        self._make_bets()
        
        self._deal_river_card()
        self._make_bets()

    def _shuffle_deck(self):
        self.deck.shuffle()

    def _deal_initial_two_cards_cards_to_each_player(self):
        for player in self.players:
            two_cards = self.deck.remove_cards(2)
            player.add_cards(two_cards)

    def _make_bets(self):
        bets = Betting(players = self.players)
        wager_amount = bets.amount_to_wager()
        round_bet_amount = bets.round_bet_amount(wagers = wager_amount)
        for player in self.players:
            if player.wants_to_fold(round_bet_amount):
                self.players.remove(player)


    def _deal_community_cards(self, number_of_cards):
        community_cards = self.deck.remove_cards(number_of_cards)
        for player in self.players:
            player.add_cards(community_cards)

    def _deal_flop_cards(self):
        self._deal_community_cards(3)

    def _deal_turn_card(self):
        self._deal_community_cards(1)
    
    def _deal_river_card(self):
        self._deal_community_cards(1)