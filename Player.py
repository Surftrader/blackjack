from abc import ABC, abstractmethod
from Deck import Deck, Card
import random
from const import MESSAGES


class AbstractPlayer(ABC):

    def __init__(self):
        self.cards = []
        self.bet = 0
        self.full_points = 0
        self.money = 50
        self.name = ''

    def change_points(self):
        total = sum([card.points for card in self.cards])
        aces = sum([card.rank == 'ace' for card in self.cards])
        while aces and total > 21:
            total -= 10
            aces -= 1
        self.full_points = total

    def take_card(self, card):
        self.cards.append(card)
        self.change_points()

    @abstractmethod
    def change_bet(self, max_bet, min_bet):
        pass

    @abstractmethod
    def ask_card(self):
        pass

    def print_cards_horizontally(self, cards: list[Card]):
        if len(cards) > 1:
            cards_lines = [card.picture.split("\n") for card in cards]
            rows = len(cards_lines[0])
            for i in range(rows):
                line_parts = [card[i] for card in cards_lines]
                print(" ".join(line_parts))
        else:
            print(cards[0])

    def print_cards(self):
        print(self, "data")
        # for card in self.cards:
        #     print(card)
        self.print_cards_horizontally(self.cards)
        print("Full points:", self.full_points)

    def __str__(self):
        return self.name


class Player(AbstractPlayer):

    def change_bet(self, max_bet, min_bet):
        while True:
            try:
                value = int(input("Make your bet: "))
                if value <= max_bet and value >= min_bet and value <= self.money:
                    self.bet = value
                    self.money -= self.bet
                    break
            except ValueError:
                print("Bet must be digit!")
        # print("Your bet is", self.bet)
        print("Your bet is", self.bet, ", money:", self.money)

    def ask_card(self):
        # TODO: int
        choice = input(MESSAGES.get("ask_card"))
        return True if choice == "y" else False


class Bot(AbstractPlayer):

    def __init__(self):
        super().__init__()
        self.max_points = random.randint(17, 20)

    def change_bet(self, max_bet, min_bet):
        self.bet = random.randint(min_bet, max_bet)
        if self.bet >= self.money:
            self.bet == self.money
        self.money -= self.bet
        # print(self, "give: ", self.bet)
        print(self, "give: ", self.bet, "money:", self.money)

    def ask_card(self):
        if self.full_points < self.max_points:
            return True
        else:
            return False


class Dealer(AbstractPlayer):

    max_points = 17

    def change_bet(self, max_bet, min_bet):
        """
        NOTE: This type is dealer so it has no bets
        """
        raise Exception("This type is dealer so it has no bets")

    def ask_card(self):
        if self.full_points < self.max_points:
            return True
        else:
            return False
