# poker_game
WIP

A Python implementation of a 7-card poker game, built for practice. Each player is dealt seven cards from a standard 52-card deck, and the game evaluates each player's best 5-card hand (high card, pairs, two pairs, full house, and so on) to determine the winner.

## How to run

```bash
python3 main.py
```

Example output:

```
Boris receives a 2 of Hearts, 7 of Diamonds, 7 of Hearts, 9 of Spades, Jack of Hearts, King of Clubs, Ace of Spades.
Boris has a Pair with a 7 of Diamonds and 7 of Hearts.
Boris has 100
Boris bets 20
Bob receives a 2 of Hearts, 4 of Diamonds, 7 of Diamonds, 9 of Hearts, Jack of Hearts, King of Clubs, Ace of Spades.
Bob has a High Card with a Ace of Spades.
Bob has 80
Bob bets 10
Boris bets 20
Bob bets 10
The winner is Boris
```

## What it does

- `poker/card.py` — represents a single playing card and creates the standard 52-card deck.
- `poker/deck.py` — holds and shuffles the deck, dealing cards to players.
- `poker/hand.py` — represents the cards held by a player.
- `poker/player.py` — represents a player and their hand.
- `poker/round.py` — runs the round: deals cards and picks the winner.
- `poker/betting.py` — runs the betting functionality 
- `poker/game.py` — runs the game for a specified number of rounds - very much WIP
- Hand validators rank each player's cards and compare them to decide who wins.

Tests live in the `tests/` directory.

## TODO:
- All players whent they make a bet should lose amount_they_have into the pot.
    - if placing a bigger bet with more cards, they should only lose the difference
    - this way they still lose the money even if they fold 
    - then winner collects pot at end of round 
    - currently a bug where winnings are calculated with reach round

## Credits

Basic game Applied Python Projects from PAKT on coursera.   
Further work developed out by Andrew Gavin 
AI LLM was only used for help with debugging as this is a learning project. 

