import random

ROCK = 'r'
SCISSORS = 's'
PAPER = 'p'
emojis = {ROCK: '🪨', SCISSORS: '✂️', PAPER: '📃'}
choices = tuple(emojis.keys())

# Scoreboard dictionary
scoreboard = {"wins": 0, "losses": 0, "ties": 0}

def get_user_choice():
    while True:
        user_choice = input('Rock, paper, or scissors? (r/p/s): ').lower()
        if user_choice in choices:
            return user_choice
        else:
            print('Invalid choice! Please enter r, p, or s.')

def display_choices(user_choice, computer_choice):
    print(f'You chose {emojis[user_choice]}')
    print(f'Computer chose {emojis[computer_choice]}')

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        print('Tie!')
        scoreboard["ties"] += 1
    elif (
        (user_choice == ROCK and computer_choice == SCISSORS) or
        (user_choice == SCISSORS and computer_choice == PAPER) or
        (user_choice == PAPER and computer_choice == ROCK)
    ):
        print('You win!')
        scoreboard["wins"] += 1
    else:
        print('You lose!')
        scoreboard["losses"] += 1

def display_scoreboard():
    print("\n--- Scoreboard ---")
    print(f"Wins: {scoreboard['wins']}")
    print(f"Losses: {scoreboard['losses']}")
    print(f"Ties: {scoreboard['ties']}")
    print("------------------\n")

def ask_continue():
    while True:
        choice = input('Continue? (y/n): ').lower()
        if choice in ['y', 'n']:
            return choice
        else:
            print("Invalid input! Please enter 'y' or 'n'.")

def play_game():
    while True:
        user_choice = get_user_choice()
        computer_choice = random.choice(choices)

        display_choices(user_choice, computer_choice)
        determine_winner(user_choice, computer_choice)
        display_scoreboard()

        should_continue = ask_continue()
        if should_continue == 'n':
            print("\nFinal Results:")
            display_scoreboard()
            break

play_game()
