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


def main():
    choices_file = "the_choices_file.csv"
    story_file = "the_story_file.txt"

    # Print Title
    print("The Itsy Bitsy Aardvark\n")

    #Read the csv file
    choices = get_choices(choices_file)


main()