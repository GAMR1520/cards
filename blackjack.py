from deck import shuffled_deck

def base_points(card):
    value = card[0]
    if value == "A":
        return 1
    if value in "JQK":
        return 10
    return int(value)


def score(hand):
    my_points = sum([base_points(card) for card in hand])
    for card in hand:
        if card[0] == "A" and my_points <= 11:
            my_points += 10
    return my_points

def draw(deck):
    return deck.pop()

my_deck = shuffled_deck()

players = 5
player_hands = [[draw(my_deck) for _ in range(6)] for p in range(players)]

for player_hand in player_hands:
    print(player_hand, score(player_hand))
