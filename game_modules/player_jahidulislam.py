from game_modules.validation_jahidulislam import get_valid_name


# Display welcome message
def show_welcome():
    print("================================")
    print("     WELCOME TO LOTTO GAME")
    print("================================")


# Get player's validated name
def get_player_name():
    player_name = get_valid_name("Enter your name: ")
    return player_name