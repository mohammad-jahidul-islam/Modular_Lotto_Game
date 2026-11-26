from game_modules.player_jahidulislam import show_welcome, get_player_name
from game_modules.validation_jahidulislam import get_yes_no
from game_modules.game_jahidulislam import play_lotto


# Main application controller
def main():

    show_welcome()

    play_game = get_yes_no("Do you want to play? (yes/no): ")

    if play_game == "yes":

        name = get_player_name()

        print(f"Welcome, {name}!")

        # Game restart loop
        while play_game == "yes":

            play_lotto(name)

            play_game = get_yes_no(
                "\nDo you want to play again? (yes/no): "
            )

        print(f"\nThank you for playing, {name}!")

    else:
        print("Thank you! Goodbye.")


# Application entry point
if __name__ == "__main__":
    main()