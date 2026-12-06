# ITSS 3311 Final Project: European Vacation Planning
# Author: Jasper Chen
# Date: 11/27/2026
# Description: This program presents player with a series of options
#              of popular European vacation destinations
#              and narrows down to one choice based on their input.
#
# ---------- Story data ----------
# Use dictionaries to store your story text, choices, and endings.
# I decided to use nested dictionary:
#   A big single dictionary at the top level, with path as its key
#   Then each path leading to the embedded dictionary of STORY, CHOICES and ENDINGS
#   Furthermore, CHOICES has its own embedded dictionary

import re

# %%

#1. create a dictionary of game path
game = {
        "Entry":{
            "STORY": "\nFirst, you can choose from two regions.",
            "CHOICES": {
                "1": "South Mediterranean",
                "2": "North Lofoten"},
            "ENDINGS": {}
            },
        # 1
        "South Mediterranean":{
            "STORY": "\nWelcome to sunny Mediterranean!  Now choose from two countries in that region.",
            "CHOICES":{
                "0": "Hold on, let me go back one step.",
                "1": "Croatia",
                "2": "Albania",
                "9": "Woops, let me restart."},
            "ENDINGS": {}
            },
        # 2
        "North Lofoten":{
            "STORY": "\nWelcome to the surreal world!  Now choose from two excursion trips on the island.",
            "CHOICES":{
                "0": "Hold on, let me go back one step.",
                "1": "Light tour",
                "2": "Fishing tour",
                "9": "Woops, let me restart."},
            "ENDINGS": {}
            },
        # 1, 1
        "Croatia":{
            "STORY": "\nYou have chosen Croatia as your destination, are you sure?",
            "CHOICES": {
                "0": "Hold on, let me go back one step.",
                "1": "Bingo, let's go!",
                "9": "Woops, let me restart all over."},
            "ENDINGS": "thank you for your choices; have fun in Adriatic mosaic of Croatia!"},
        # 1, 2
        "Albania":{
            "STORY": "\nYou have chosen Albania as your destination, are you sure?",
            "CHOICES": {
                "0": "Hold on, let me go back one step.",
                "1": "Bingo, let's go!",
                "9": "Woops, let me restart all over."},
            "ENDINGS": "thank you for your choices; have fun in Albanian historic stone towns!"},
        # 2, 1
        "Light tour": {
            "STORY": "\nYou have chosen a northern light tour, are you sure?.",
            "CHOICES": {
                "0": "Hold on, let me go back one step.",
                "1": "Bingo, let's go!",
                "9": "Woops, let me restart all over."},
            "ENDINGS": "thank you for your choices; wish you an awesome Arctic aurora show!"},
        # 2, 2
        "Fishing tour": {
            "STORY": "\nYou have chosen a fishing expedition, are you sure?",
            "CHOICES": {
                "0": "Hold on, let me go back one step.",
                "1": "Bingo, let's go!",
                "9": "Woops, let me restart all over."},
            "ENDINGS": "thank you for your choices; wish you a wonderful fishing expedition!"}
}

# %%
# ---------- Functions ----------
def is_valid_name(name):
    pattern = r"^[a-zA-Z\s]+$"    # Letters and spaces only
    return bool(re.fullmatch(pattern, name))

def get_name():
    # Prompts for and returns the input name
    # Ask for the player's name. Handle bad input (an empty name).
    while True:
        name = input("Enter your name (letters and spaces only): ").strip()
        try:
            if not name: # TODO:
                raise ValueError ("Valid name please! Can't be blank.")
            if not is_valid_name (name):
                raise ValueError ("Valid name of letters and spaces please! ")
            break
        except ValueError as err:
            print (f"Error: {err}")

    return name

# %%

def print_welcome(name):
    # Print a welcome message with the player's name and the rules.
    print (f"Welcome to the European vacation planning, {name}!  \nYou will choose from different options and pick your next European vacation spot.")    

# %%
def get_story(path):
    # Returns the story text for the current path.
    global game
    return game[path]["STORY"]

# %%

def get_choices(path):
    # Returns the available choices for the current path.
    global game
    return game[path]["CHOICES"]


# %%

def start_game():
    # Initializes the game
    # start from the beginning
    # and set choices history accordingly
    global choices
    choices = ["Entry"]
    return "Entry"

# %%

def print_choices(path):
    # print choices of current path
    # one on each line
    for key, value in get_choices(path).items():
        print(f"{key}: {value}")

# %%

def make_choice(path):
    # Presents the choices for the current path, updates the game state,
    # and returns the next path.
    # Show the story and choices, get a valid answer (use try/except
    # for numbers), let the player go back or restart, and return the next path.
    global choices
    global game
    
    print_choices(path)
    while True:
        try:
            choice_made = input("Please make your choice: ")
            if path != "Entry" and choice_made == "0":
                # go back one level
                choices.pop()
                return choices[-1]
            elif path != "Entry" and choice_made == "9":
                # restart
                path = start_game()
                print(get_story(path))
                print_choices(path)
            elif game[path]["ENDINGS"] == {} and choice_made in ['1', '2']:
                choices.append(game[path]["CHOICES"][choice_made])
                return game[path]["CHOICES"][choice_made]
            elif game[path]["ENDINGS"] != {} and choice_made in ['1']:
                return game[path]["CHOICES"]['1']
            else:
                raise ValueError ("Number out of range")
        except ValueError as err:
            print (f"Error: {err}")

# %%

def play_again():
    # Prompts for and returns 'Y' if the player chooses to play again.
    # Ask "Would you like to play again? (Y/N)" and handle bad input.
    while True:
        try:
            answer = input("Would you like to play again? (Y/N) ")
            if answer.upper() in ("Y", "N"):
                return answer.upper()
            else:
                raise ValueError ("Input must be 'Y' or 'N'.")
        except ValueError as err:
            print (f"Invalid input: {err} Please try again!")

# %%

def print_end_message(name, ending):
    # Prints the end message based on the ending achieved.
    print (f"\nDear {name}, {ending}")
    
# %%

# ---------- Main program ----------
# History of the paths the player has visited in this game.
choices = []

def main():
    global choices
    global game
    # Get the user's name
    name = get_name()
    # Print the welcome message and rules
    print_welcome(name)
    # Main game loop
    while True:
        # Start the game and get the first path
        current_path = start_game()
        while True:
            print(get_story(current_path))
            # Keep making choices until the player reaches an ending
            current_path = make_choice(current_path)
            if (current_path == "Bingo, let's go!"):
                # This is one of the endings
                # Print the end message
                # Note current_path no longer has the previous choice
                # Need to get it from the choices list
                print_end_message(name, game[choices[-1]]["ENDINGS"])
                break;

        # Check if the user wants to play again
        replay = play_again()
        if replay != "Y":
            break

    print (f"\nThanks for playing.  Bye, {name}!")

if __name__ == "__main__":
    main()

# %%
