class Hand():
    def __init__(self):
        self.cards = []


    def add_cards(self, cards):
        copy = self.cards[:]
        copy.extend(cards)
        copy.sort()
        self.cards = copy

    def __repr__(self):
        cards_as_strings = [str(card) for card in self.cards]
        return ", ".join(cards_as_strings)

    @property 
    def _rank_validations_from_best_to_worst(self):
        return (
            ("Royal Flush", self._royal_flush),
            ("Straight Flush", self._straight_flush),
            ("Four of a Kind", self._four_of_a_kind),
            ("Full House", self._full_house),
            ("Flush", self._flush),
            ("Straight", self._straight),
            ("Three of a Kind", self._three_of_a_kind),
            ("Two Pairs", self._two_pair),
            ("Pair", self._pair),
            ("High Card", self._high_card),
            ("No Cards", self._no_card)
        )
    

    def best_rank(self):
        for rank in self._rank_validations_from_best_to_worst:
            name, validator_func = rank
            if validator_func():
                return name

    def _royal_flush(self) -> bool:
        is_straight_flush = self._straight_flush()
        if not is_straight_flush:
            return False
        is_royal = self.cards[-1].rank == "Ace"
        return is_straight_flush and is_royal

    def _straight_flush(self) -> bool:
        return self._straight() and self._flush()

    def _four_of_a_kind(self):
        ranks_with_four_of_a_kind = self._ranks_with_counts(4)
        return len(ranks_with_four_of_a_kind) == 1


    def _full_house(self) -> bool:
        return self._three_of_a_kind() and self._pair()

    def _flush(self) -> bool:
        suits_that_occur_5_or_more_times = {
            suit: suit_count
            for suit, suit_count  in self._card_suit_counts.items()
            if suit_count >= 5
        }
        return len(suits_that_occur_5_or_more_times) == 1

    def _straight(self) -> bool:
        if len(self.cards) < 5:
            return False
        rank_indexes = [card.rank_index for card in self.cards]
        starting_rank_index = rank_indexes[0]
        last_index = rank_indexes[-1]
        straight_consec_indexes = list(range(starting_rank_index, last_index + 1))
        return rank_indexes ==  straight_consec_indexes


    def _three_of_a_kind(self) -> bool:
         ranks_with_three_of_a_kind = self._ranks_with_counts(3)
         return len(ranks_with_three_of_a_kind) == 1

    def _two_pair(self) -> bool:
         ranks_with_pairs = self._ranks_with_counts(2)
         return len(ranks_with_pairs) == 2


    def _pair(self) -> bool:
         ranks_with_pairs = self._ranks_with_counts(2)
         return len(ranks_with_pairs) == 1

    def _high_card(self) -> bool:
        return len(self.cards) >= 2

    def _no_card(self) -> bool:
        return len(self.cards) == 0

    def _ranks_with_counts(self, counts):
        return {
                rank: rank_count
                for rank, rank_count in self._card_rank_counts.items()
                if rank_count == counts
            }

    @property
    def _card_suit_counts(self):
        card_suit_counts = {}
        for card in self.cards:
            card_suit_counts.setdefault(card.suit, 0)
            card_suit_counts[card.suit] += 1
        return card_suit_counts

    @property
    def _card_rank_counts(self):
        card_rank_counts = {}
        for card in self.cards:
            card_rank_counts.setdefault(card.rank, 0)
            card_rank_counts[card.rank] += 1
        return card_rank_counts