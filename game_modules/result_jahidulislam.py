# Calculate match percentage
def calculate_percentage(correct_guesses, total_rounds):
    percentage = (correct_guesses / total_rounds) * 100
    return percentage


# Display final game results
def show_result(player_name, computer_number, player_guess,
                correct_guesses, total_rounds, total_winnings):

    match_percentage = calculate_percentage(correct_guesses, total_rounds)

    print("\n========== GAME RESULT ==========")
    print(f"Player: {player_name}")
    print(f"Computer number: {computer_number}")
    print(f"Your guessed number: {player_guess}")
    print(f"Correct guesses: {correct_guesses}/{total_rounds}")
    print(f"Match percentage: {match_percentage:.2f}%")
    print(f"Total winnings: €{total_winnings}")

    if correct_guesses == total_rounds:
        print("Congratulations! You completed all rounds!")

    print("=================================")