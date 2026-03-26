# Task 1

# incorrect names list
incorrect_names = []

# User inputs a name
name = input("Enter your name: ")

# Use while loop to check if "john" is mentioned
while name.strip().lower() != "john":

    # Stores & adds the incorrect names on list until "john" is entered
    incorrect_names.append(name) 
    name = input("Enter your name: ")

    # loop stops when "john" is entered and prints all incorrect names
print(f"Incorrect names: {incorrect_names}")
 