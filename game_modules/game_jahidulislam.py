import random

from game_modules.validation_jahidulislam import get_valid_number
from game_modules.prize_jahidulislam import calculate_prize
from game_modules.result_jahidulislam import show_result


# Main game engine
def play_lotto(player_name):

    total_rounds = 6
    base_prize = 100
    total_winnings = 0
    correct_guesses = 0

    # Display game rules
    print("\n========== GAME RULES ==========")
    print("Guess a number between 1 and 6.")
    print("There are 6 rounds.")
    print("Prize money increases in each round.")
    print("A wrong guess will end the game.")
    print("================================")

    # Run six rounds
    for round_number in range(1, total_rounds + 1):

        print(f"\n----- ROUND {round_number} OF {total_rounds} -----")

        computer_number = random.randint(1, 6)

        player_guess = get_valid_number(
            "Enter your guess (1-6): ", 1, 6
        )

        print(f"Computer number: {computer_number}")

        # Check the player's guess
        if player_guess == computer_number:

            round_prize = calculate_prize(base_prize, round_number)

            total_winnings += round_prize
            correct_guesses += 1

            print("Correct guess!")
            print(f"You won €{round_prize}!")
            print(f"Total winnings: €{total_winnings}")

        else:
            print("Wrong guess! Game Over.")
            break

    # Display final result
    show_result(
        player_name,
        computer_number,
        player_guess,
        correct_guesses,
        total_rounds,
        total_winnings
    )