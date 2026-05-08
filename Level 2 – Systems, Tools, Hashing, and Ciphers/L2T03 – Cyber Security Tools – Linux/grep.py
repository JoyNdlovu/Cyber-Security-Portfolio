#!/usr/bin/python3


"""
This script searches for a specified string (needle)
within lines of input.

"""

import sys


def match(source, needle):

    """
    Searches for needle in source lines.

    """

 # Loop through every line
    for line in source:

        # Check if needle exists in line
        if needle in line:

            # Print matching line
            print(line, end="")


if __name__ == "__main__":

    # If only needle is provided
    if len(sys.argv) == 2:

        # Read from standard input
        needle = sys.argv[1]

        # Search stdin
        match(sys.stdin, needle)

    # If needle and filename are provided
    elif len(sys.argv) == 3:

        needle = sys.argv[1]
        filename = sys.argv[2]

        try:
            # Open file and search inside it
            with open(filename, "r") as file:
                match(file, needle)

        except FileNotFoundError:
            print("File not found")
