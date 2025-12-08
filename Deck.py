from const import PRINTED, RANKS
from Suits import Suits
from itertools import product
from random import shuffle


class Card:
    def __init__(self, suit, rank, picture, points):
        self.suit = suit
        self.rank = rank
        self.picture = picture
        self.points = points

    def __str__(self):
        return self.picture + '\nPoints: ' + str(self.points)


class Deck:

    def __init__(self):
        self.cards = self._generate_deck()
        shuffle(self.cards)

    def _generate_deck(self):
        cards = []
        for suit, rank in product(Suits, RANKS):
            if rank == 'ace':
                points = 11
            elif rank.isdigit():
                points = int(rank)
            else:
                points = 10
            picture = PRINTED.get(rank)
            c = Card(suit=suit, rank=rank, points=points, picture=picture)
            cards.append(c)
        return cards

    def get_card(self):
        try:
            return self.cards.pop()
        except IndexError:
            self.cards = self._generate_deck()
            shuffle(self.cards)
            return self.cards.pop()

    def __len__(self):
        return len(self.cards)
