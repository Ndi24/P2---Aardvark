# PROG1700 - Problem Set 4
# Ndidi Ezurike
# December 8th, 2024

# This program presents the user with a “Mad Libs” type game,
#  where a choice of random words are read from a file, then
#  interjected into a story read from another file.

import csv

# Function to read choices from the csv file into a list
def get_choices(filename):
    choices = []
    with open(filename, "r") as file:
        fileData = csv.reader(file)

        for row in fileData:
            choices.append(row)

    return choices

#Function to have user choose from the choices
def get_user_choice(word_type):
    print(f"Please choose {word_type[0]}: ")

    #List for the lettering of choices
    letters = ["a","b", "c", "d", "e"]
    # Loop to display the 5 choices
    for index in range(1, 6):
        print(f"{letters[index]}) {word_type[index]}")

    # Make sure valid answer is given
    while True:
        user_answer = input("Enter choice (a-e): ").lower()
        if user_answer in letters:
            choice_index = letters.index(user_answer) + 1

            return word_type[choice_index]
        


def main():
    choices_file = "the_choices_file.csv"
    story_file = "the_story_file.txt"

    # Print Title
    print("The Itsy Bitsy Aardvark\n")

    #Read the csv file
    choices = get_choices(choices_file)

    user_selected_choices = []

    # Loop to go through each row of choices list and select 
    # one word from the user
    for row in choices:
        user_selected_word = get_user_choice(row)

        # Add selected word to user selected choices list
        user_selected_choices.append(user_selected_word)
        print()


main()