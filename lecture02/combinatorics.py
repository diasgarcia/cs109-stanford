import itertools
import math


def main():
    cards = make_deck()
    all_hands = itertools.combinations(cards, 5)

    # 2.598.960 mãos possíveis
    for hand in all_hands:
        print(hand)

# def main():
#     total = math.comb(52, 5)
#     print(total)


def make_deck():
    values = "23456789TJQKA"
    suits = "CDHS"
    cards = []

    for value in values:
        for suit in suits:
            cards.append(value + suit)

    return cards


if __name__ == "__main__":
    main()
