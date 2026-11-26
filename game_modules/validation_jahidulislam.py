def get_yes_no(message):

    answer = input(message).strip().lower()

    while answer not in ["yes", "no"]:
        print("Please enter yes or no.")
        answer = input(message).strip().lower()

    return answer

# Validate player's name
def get_valid_name(message):

    name = input(message).strip()

    while name == "":
        print("Name cannot be empty.")
        name = input(message).strip()

    return name

# Validate player's number
def get_valid_number(message, min_value, max_value):

    while True:

        try:
            number = int(input(message))

            if min_value <= number <= max_value:
                return number

            print(f"Please enter a number between {min_value} and {max_value}.")

        except ValueError:
            print("Invalid input. Please enter a whole number.")