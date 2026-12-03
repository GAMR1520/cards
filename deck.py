from random import shuffle

suits = ["♦", "♣", "♥", "♠"]
values = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]

def full_deck():
    for suit in suits:
        for value in values:
            yield f"{value}{suit}"

def shuffled_deck():
    deck = list(full_deck())
    shuffle(deck)
    return deck
