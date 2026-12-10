# poker_game

A Python implementation of a 7-card poker game, built for practice. Each player is dealt seven cards from a standard 52-card deck, and the game evaluates each player's best 5-card hand (high card, pairs, two pairs, full house, and so on) to determine the winner.

## How to run

```bash
python3 main.py
```

Example output:

```
Boris receives a 4 of Clubs, 4 of Diamonds, 9 of Clubs, 9 of Spades, Jack of Clubs, Queen of Diamonds, Ace of Hearts.
Boris has a Two Pairs with a 4 of Clubs and 4 of Diamonds and 9 of Clubs and 9 of Spades.
Bob receives a 4 of Clubs, 4 of Diamonds, 4 of Spades, 9 of Clubs, Jack of Clubs, Queen of Diamonds, Queen of Spades.
Bob has a Full House with a 4 of Clubs and 4 of Diamonds and 4 of Spades and Queen of Diamonds and Queen of Spades.
The winner is Bob
```

## What it does

- `poker/card.py` — represents a single playing card and creates the standard 52-card deck.
- `poker/deck.py` — holds and shuffles the deck, dealing cards to players.
- `poker/hand.py` — represents the cards held by a player.
- `poker/player.py` — represents a player and their hand.
- `poker/game.py` — runs the game: deals cards and picks the winner.
- Hand validators rank each player's cards and compare them to decide who wins.

Tests live in the `tests/` directory.

## Credits

Basic game Applied Python Projects from PAKT on coursera. 
Further work developed out by Andrew Gavin 

