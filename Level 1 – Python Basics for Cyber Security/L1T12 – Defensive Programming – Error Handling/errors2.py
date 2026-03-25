# This example program is meant to demonstrate errors.
 
# There are some errors in this program. Run the program, look at the error messages, and find and fix the errors.

animal = "Lion" # Syntax error, lion must be a string and in qoutes("")
animal_type = "cub"
number_of_teeth = 16

full_spec = (f"This is a {animal}. It is a {animal_type} and it has {number_of_teeth} teeth.")
# Logical Error, swapped the variables so the sentence makes sense.
# Syntax Error, added the parentheses and the "f" to make this an f-string.

print(full_spec)
# Syntax error, misisng parentheses added
