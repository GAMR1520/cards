from time import sleep
from functools import total_ordering
from random import shuffle

from deck import full_deck

class Card:
    def __init__(self, card):
        self.value = card[0:-1]
        self.suit = card[-1]

    @property
    def base(self):
        try:
            return int(self.value)
        except ValueError:
            if self.value == "A":
                return 1
            if self.value in "JQK":
                return 10

    @property
    def is_ace(self):
        return self.value == "A"

    def __str__(self):
        return f"{self.value}{self.suit}"


class Deck:
    def __init__(self):
        self.cards = [Card(c) for c in full_deck()]
        self.shuffle()

    def __iadd__(self, cards):
        for c in cards:
            if not isinstance(c, Card):
                raise NotImplemented("Must be a sequence of cards")
        self.cards += cards
        return self

    def __str__(self):
        return " ".join([str(c) for c in self.cards])

    def shuffle(self):
        shuffle(self.cards)

    def draw(self):
        return self.cards.pop()

@total_ordering
class Hand:
    def __init__(self, cards: list[Card]):
        self.cards = cards

    @property
    def score(self):
        points = sum(c.base for c in self.cards)
        for c in self.cards:
            if c.is_ace and points <= 11:
                points += 10
        if(points > 21):
            return None
        return points

    @property
    def bust(self):
        return self.score is None

    def __iadd__(self, card):
        if not isinstance(card, Card):
            raise NotImplemented("Must be a Card")
        self.cards.append(card)
        return self

    def clear(self):
        cards = list(self.cards)
        self.cards = []
        return cards


    def __str__(self):
        return f"[{", ".join([str(c) for c in self.cards])}] ({self.score or "X"})"

    def __gt__(self, hand):
        if not isinstance(hand, Hand):
            raise NotImplemented("Must be a Hand")
        return self.score is not None and self.score > hand.score

    def __eq__(self, hand):
        if not isinstance(hand, Hand):
            raise NotImplemented("Must be a Hand")
        return self.score == hand.score

@total_ordering
class Player:
    def __init__(self, label):
        self.label = label
        self.hand = Hand([])

    @property
    def score(self):
        return self.hand.score

    def __str__(self):
        return f"{self.label}: {self.hand}"

    def wants_another_card(self):
        return input(f"{self.hand} - Another card? ").lower().startswith("y")

    def __gt__(self, player):
        if not isinstance(player, Player):
            raise NotImplemented("Must be a Player")
        return self.hand is not None and self.hand > player.hand

    def __eq__(self, player):
        if not isinstance(player, Player):
            raise NotImplemented("Must be a Player")
        return self.hand == player.hand


class Dealer(Player):
    def __init__(self, hit_below):
        self.hit_below = hit_below
        super().__init__("Dealer")

    def wants_another_card(self):
        print(self.hand)
        sleep(1)
        return self.hand.score < self.hit_below

class BlackJack:
    def __init__(self, n_players):
        self.deck = Deck()
        self.players = [Player(f"player_{i+1}") for i in range(n_players)]
        self.dealer = Dealer(17)

    @property
    def all_players(self):
        return self.players + [self.dealer]

    def shuffle(self):
        for p in self.all_players:
            self.deck += p.hand.clear()
        self.deck.shuffle()

    def deal(self):
        for _ in range(2):
            for p in self.all_players:
                p.hand += self.deck.draw()
        self.current_player = 0

    def turn(self, p):
        print(f"\n{p.label}'s turn")
        sleep(0.5)
        while not p.hand.bust:
            if p.wants_another_card():
                p.hand += self.deck.draw()
            else:
                break
        else:
            print("BUST!!")
            print(p)

    def play(self):
        self.shuffle()
        self.deal()

        print(self.deck)

        for p in self.all_players:
            self.turn(p)
        print(f"\n{self.dealer}")
        for p in self.players:
            if p.hand.bust:
                print(f"{p.label} is BUST with {p.hand}!")
            elif p > self.dealer:
                print(f"{p.label} wins with {p.hand}!")
            else:
                print(f"{p.label} loses with {p.hand}!")


    def __str__(self):
        return "\n".join([str(p) for p in self.all_players])

print()
game = BlackJack(5)

while True:
    game.play()
    if not input("\nplay again? [y/n]").lower().startswith("y"):
        print("\nThanks for playing, bye")
        break
