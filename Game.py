import Player
from Deck import Deck
from const import MESSAGES, NAMES

import random


class Game:
    max_pl_count = 4

    def __init__(self):
        self.players = []
        self.player = None
        self.player_pos = None
        self.dealer = Player.Dealer()
        self.all_players_count = 1
        self.deck = Deck()
        self.max_bet, self.min_bet = 20, 0

    @staticmethod
    def _ask_starting(message):
        # TODO: any value
        while True:
            choice = input(message)
            if choice == 'n':
                return False
            elif choice == 'y':
                return True

    def _launching(self):
        # TODO: try int
        while True:
            bots_count = int(input('Hello, write bots count: '))
            if bots_count <= self.max_pl_count - 1:
                break
        self.all_players_count = bots_count + 1

        for i in range(bots_count):
            b = Player.Bot()
            b.name = NAMES[i]
            self.players.append(b)
            print(b, " is created")

        self.player = Player.Player()
        self.player_pos = random.randint(0, self.all_players_count)
        print("Your position:", self.player_pos)
        self.players.insert(self.player_pos, self.player)

    def ask_bet(self):
        for player in self.players:
            player.change_bet(self.max_bet, self.min_bet)

    def first_descr(self):
        for player in self.players:
            for _ in range(2):
                card = self.deck.get_card()
                player.take_card(card)

        dealer_card = self.deck.get_card()
        self.dealer.take_card(dealer_card)
        self.dealer.print_cards()

    def check_stop(self, player):
        if player.full_points >= 21:
            return True
        return False

    def remove_player(self, player):
        player.print_cards()
        if isinstance(player, Player.Player):
            print("You are fall!")
        elif isinstance(player, Player.Bot):
            print(player, "is fall!")
        self.players.remove(player)

    def ask_cards(self):
        for player in self.players:

            while player.ask_card():
                card = self.deck.get_card()
                player.take_card(card)

                is_stop = self.check_stop(player)
                if is_stop:
                    if player.full_points > 21 or isinstance(player, Player.Player):
                        self.remove_player(player)
                    break

                if isinstance(player, Player.Player):
                    player.print_cards()

    def check_winner(self):
        if self.dealer.full_points > 21:
            # all win
            print("Dealer is fall! All players in game are win!")
            for winner in self.players:
                winner.money += winner.bet * 2

        else:
            for player in self.players:
                if player.full_points == self.dealer.full_points:
                    player.money += player.bet
                    print(MESSAGES.get("eq").format(
                        player=player,
                        points=player.full_points))
                elif player.full_points > self.dealer.full_points:
                    player.money += player.bet * 2
                    if isinstance(player, Player.Bot):
                        print(MESSAGES.get("win").format(player))
                    elif isinstance(player, Player.Player):
                        print("You are win!")
                    # check with each player
                elif player.full_points < self.dealer.full_points:
                    if isinstance(player, Player.Bot):
                        print(MESSAGES.get("lose").format(player))
                    elif isinstance(player, Player.Player):
                        print("You are lose!")

    # def presente_winner(self, winner_list):
    #     for winner in winner_list:
    #         winner.money += winner.bet * 2

    def play_with_dealer(self):
        while self.dealer.ask_card():
            dealer_card = self.deck.get_card()
            self.dealer.take_card(dealer_card)
        self.dealer.print_cards()

    def reset_cards(self):
        updated_players = []
        for player in self.players:
            player.cards = []
            updated_players.append(player)
        self.players = updated_players

        self.dealer.cards = []
        self.player.cards = []

    def start_game(self):
        message = MESSAGES.get('ask_start')
        # TODO: max players count?
        if not self._ask_starting(message=message):
            exit(1)

        # generating data for starting
        self._launching()

        while True:
            # ask about bet
            self.ask_bet()

            # give the first cards to the players
            self.first_descr()

            # print player cards after first deal
            self.player.print_cards()

            # ask player about cards
            self.ask_cards()

            self.play_with_dealer()

            self.check_winner()

            if not self._ask_starting(MESSAGES.get("rerun")):
                break

            # reset the participants' cards
            self.reset_cards()

            # else TODO: change players pos
            # TODO: check all players money (if I lose (remove me) and whatch how to play bots)

            # if you want to continue game
            # if not -> exit
            # else: lancher() should be gotten out in outside function
            # and start_game should be run by recursion (or while)
