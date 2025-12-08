from Game import Game


if __name__ == '__main__':
    try:
        g = Game()
        g.start_game()

        print("Money", g.player.money)
        print("\n\nDONE")
    except KeyboardInterrupt:
        print("\nThe Game was interrupted by player!")
