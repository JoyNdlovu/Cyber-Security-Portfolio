#!/usr/bin/python3


"""
This script processes input either from standard input (stdin) or from a
specified file.

"""

import sys

def std_in():

    """
    Read from standard input and print each line.
    """

    # Loop through each line from keyboard input.
    for line in sys.stdin:

        # Print the line.
        print(line,end="")


def infile(file):
    """
    Reads from a file and prints its contents.
    
    """
    
    try:
        # Open the file in read mode
        with open(file, "r") as f:

            # Read and print each line
            for line in f:
                print(line, end="")

    except FileNotFoundError:

        # Print error if file does not exist
        print("File not found")
        

if __name__ == "__main__":

     # Check if filename was provided
    if len(sys.argv) > 1:

        # Use the second argument as filename
        infile(sys.argv[1])

    else:

        # Read from standard input
        std_in()

