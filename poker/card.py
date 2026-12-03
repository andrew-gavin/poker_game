class Card():
    SUITS = ("Hearts","Clubs","Spades","Diamonds")
    RANK = ("2", "3", "4", "5", "6", "7", "8", "9", "10", 
            "Jack", "Queen", "King", "Ace")

    @classmethod
    def create_std_52_cards(cls):
        return [
            cls(rank = rank, suit = suit)
            for suit in cls.SUITS
            for rank in cls.RANK
        ]
      
    def __init__(self, rank, suit):
        if rank not in self.RANK:
            raise ValueError(f"Invalid Rank. Rank must be one of the following: {self.RANK}")
        if suit not in self.SUITS:
            raise ValueError(f"Invalid Suit. Suit must be one of the following: {self.SUITS}")
        self.rank = rank 
        self.suit = suit
        self.rank_index = self.RANK.index(self.rank)

    def __str__(self):
        return f"{self.rank} of {self.suit}"

    def __repr__(self):
        return f"Card('{self.rank}','{self.suit}')"

    def __eq__(self, other) -> bool:
        return self.rank == other.rank and self.suit == other.suit

    def __lt__(self, other):
        if self.rank == other.rank: # if ranks are equal, compare suits
            return self.suit < other.suit 

        return self.rank_index < other.rank_index