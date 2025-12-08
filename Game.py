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
        self.dealer.name = "Dealer"
        self.all_players_count = 1
        self.deck = Deck()
        self.max_bet, self.min_bet = 20, 0

    @staticmethod
    def _ask_starting(message):
        while True:
            choice = input(message)
            if choice == 'n':
                return False
            elif choice == 'y':
                return True

    def _launching(self):
        while True:
            try:
                print("The number of bots must be from 1 to 4")
                bots_count = int(input('Hello, write bots count: '))
                if bots_count <= self.max_pl_count:
                    break
            except ValueError:
                continue

        self.all_players_count = bots_count + 1

        for i in range(bots_count):
            b = Player.Bot()
            b.name = NAMES[i]
            self.players.append(b)
            print(b, " is created")

        self.player = Player.Player()
        name = input("What is your name: ")
        self.player.name = name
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
        for player in self.players.copy():

            while player.ask_card():
                card = self.deck.get_card()
                player.take_card(card)

                is_stop = self.check_stop(player)

                if isinstance(player, Player.Player):
                    player.print_cards()
                if is_stop:
                    if player.full_points > 21:
                        print(f"{player.name} has an excess of points!")
                        break
                    elif player.full_points == 21:
                        break

    def check_winner(self):
        dealer_points = self.dealer.full_points

        def print_result(player, result_key_user, result_key_bot):
            if isinstance(player, Player.Player):
                print(result_key_user)
            else:
                print(MESSAGES.get(result_key_bot).format(player))

        if dealer_points > 21:
            # all win
            print("Dealer is fall!")
            for winner in self.players:
                if winner.full_points <= 21:
                    winner.money += winner.bet * 2
                else:
                    print_result(winner, "You lose!", "lose")
            return

        for player in self.players:
            player_points = player.full_points

            if player_points == dealer_points:
                player.money += player.bet
                print(MESSAGES.get("eq").format(
                    player=player, points=player_points))
                continue

            if player_points > 21:
                print_result(player, "You lose!", "lose")
                continue

            if player_points > dealer_points:
                player.money += player.bet * 2
                print_result(player, "You win!", "win")
                continue

            print_result(player, "You lose!", "lose")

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

    def remove_bankrupts(self):
        for player in self.players.copy():
            if player.money <= 0:
                print(f"Player {player.name} leaves the game")
                self.remove_player(player)

    def start_game(self):
        message = MESSAGES.get('ask_start')
        if not self._ask_starting(message=message):
            exit(1)

        # generating data for starting
        self._launching()

        while True:
            # ask about bet
            self.ask_bet()

            # give the first cards to the players
            self.first_descr()

            if self.player in self.players:
                # print player cards after first deal
                self.player.print_cards()
            else:
                print("You are watching a game of bots")

            # ask player about cards
            self.ask_cards()

            self.play_with_dealer()

            self.check_winner()

            self.remove_bankrupts()

            if self.player in self.players:
                if not self._ask_starting(MESSAGES.get("rerun")):
                    break

            if len(self.players) == 0:
                print("Game over!")
                break

            # reset the participants' cards
            self.reset_cards()

            # TODO: change players position
