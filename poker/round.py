from poker.betting import Betting

class Round():

    def __init__(self, deck, players):
        self.players = players
        self.deck = deck

    def play(self):
        for player in self.players:
            print(f"{player.name} has {player.amount_they_have}")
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

        self._declare_round_winner()

    def _define_bets(self):
        self.bets = Betting(players = self.players)
        self.round_bet_amount = self.bets.amount_to_wager()        

    def _shuffle_deck(self):
        self.deck.shuffle()

    def _deal_initial_two_cards_cards_to_each_player(self):
        for player in self.players:
            two_cards = self.deck.remove_cards(2)
            player.add_cards(two_cards)
            print(f"{player.name} receives {two_cards[0]}, {two_cards[1]}.")

    def _make_bets(self):
        self._define_bets()
        folding_players = self.bets.player_bets_or_folds(round_bet = self.round_bet_amount)
        for player in folding_players:
            self.players.remove(player)
            print(f"{player.name} folds.")
        for player in self.players:
            print(f"{player.name} bets {self.round_bet_amount}")

        

    def _deal_community_cards(self, number_of_cards):
        community_cards = self.deck.remove_cards(number_of_cards)
        cards = community_cards if isinstance(community_cards, list) else [community_cards]
        print(f"Everyone receives {', '.join(str(card) for card in cards)}.")
        for player in self.players:
            player.add_cards(community_cards)

    def _deal_flop_cards(self):
        self._deal_community_cards(3)

    def _deal_turn_card(self):
        self._deal_community_cards(1)
    
    def _deal_river_card(self):
        self._deal_community_cards(1)

    def _declare_round_winner(self):
        self._define_bets()
        for player in self.players:
            index, hand_name, hand_cards = player.best_hand()
            hand_card_strings = [str(cards) for cards in hand_cards]
            hand_card_strings = " and ".join(hand_card_strings)
            print(f"{player.name} has a {hand_name} with a {hand_card_strings}.")
            self.bets.players_win_or_lose_wagers(self.round_bet_amount)
        winner = max(self.players)
        print(f"The winner is {winner.name} who finishes with {winner.amount_they_have}")