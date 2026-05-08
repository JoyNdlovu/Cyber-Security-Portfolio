#!/usr/bin/python3


"""
This script processes command-line arguments to stimulate a simplified echo
command. It concetenates the argument into a single string and prints the
result to standard output (stdout).

"""

import sys

def array_to_string(arr):
    """
    Converts a list of strings into a single concatenated string with spaces
    between each element.

    """
    return " ".join(arr)

if __name__ == "__main__":
    
    # Remove the script name from arguments
    arguments = sys.argv[1:]

    # Print the joined string
    print(array_to_string(arguments))


