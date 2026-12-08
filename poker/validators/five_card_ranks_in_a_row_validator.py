class FiveCardRanksInARowValidator():

    @property
    def _straight_flush_card_batches(self):
        return [
            five_cards
            for five_cards in self._collections_of_five_cards_in_row
            if len({card.suit for card in five_cards}) == 1
        ]
    
    @property
    def _collections_of_five_cards_in_row(self):
        index = 0
        final_index = len(self.cards) - 1
        collections_of_five_straight_cards_in_a_row = []
        while index + 4 <= final_index:
            next_five_cards = self.cards[index:index + 5]
            next_five_rank_indeces = [card.rank_index for card in next_five_cards]
            if self._every_element_increasing_by_one(next_five_rank_indeces): # returns true or false
                collections_of_five_straight_cards_in_a_row.append(next_five_cards)
            
            index += 1

        return collections_of_five_straight_cards_in_a_row

        
    def _every_element_increasing_by_one(self, rank_indexes):
            starting_rank_index = rank_indexes[0]
            last_index = rank_indexes[-1]
            straight_consec_indexes = list(range(starting_rank_index, last_index + 1))
            return rank_indexes ==  straight_consec_indexes

    