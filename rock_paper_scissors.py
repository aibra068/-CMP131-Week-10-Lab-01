# Student Name: amaney ibrahim
# Course Number: CMP 131
# Week Number: 10
# Lab Number: 01
# Assignment Title: Rock, Paper, Scissors
# Date: November 26, 2026

# Import the random module
import random


# Generate and return the computer's choice
def get_computer_choice():
    number = random.randint(1, 3)

    if number == 1:
        choice = "rock"
    elif number == 2:
        choice = "paper"
    else:
        choice = "scissors"

    return choice


# Get and return the user's choice
def get_user_choice():
    choice = input("Enter rock, paper, or scissors: ")
    choice = choice.strip()
    choice = choice.lower()

    # Validate the user's choice
    while choice != "rock" and choice != "paper" and choice != "scissors":
        print("Invalid choice. Please try again.")
        choice = input("Enter rock, paper, or scissors: ")
        choice = choice.strip()
        choice = choice.lower()

    return choice


# Determine and return the winner
def determine_winner(user, computer):
    if user == computer:
        result = "tie"
    elif user == "rock" and computer == "scissors":
        result = "user"
    elif user == "paper" and computer == "rock":
        result = "user"
    elif user == "scissors" and computer == "paper":
        result = "user"
    else:
        result = "computer"

    return result


# Main function
def main():
    print("ROCK, PAPER, SCISSORS")
    print()

    result = "tie"

    # Continue playing until there is a winner
    while result == "tie":

        # Generate the computer's choice and get the user's choice
        computer = get_computer_choice()
        user = get_user_choice()

        # Display both choices
        print()
        print("Your choice:", user)
        print("Computer's choice:", computer)

        # Determine the winner
        result = determine_winner(user, computer)

        # Explain the result of the round
        if result == "tie":
            print("Both players selected the same choice.")
            print("It's a tie! Play again.")
        else:
            if user == "rock" and computer == "scissors":
                print("Rock smashes scissors.")
            elif user == "scissors" and computer == "rock":
                print("Rock smashes scissors.")
            elif user == "paper" and computer == "rock":
                print("Paper wraps rock.")
            elif user == "rock" and computer == "paper":
                print("Paper wraps rock.")
            else:
                print("Scissors cut paper.")

            # Display the winner
            if result == "user":
                print("You win!")
            else:
                print("The computer wins!")

        print()


# Start the program
main()