# Task 1 

user_input = input("Enter a string: ")
final_string = ""

for i in range(len(user_input)): 
    # check if word index is even

    if i % 2 == 0:
        final_string += user_input[i].upper()
    
    else:
        final_string += user_input[i].lower()

print(final_string)


# use split method on original to list of words.
words = user_input.split()
new_words_list = []

for i in range(len(words)): 
    if i % 2 == 0: 
        new_words_list.append(words[i].upper())
    else:
        new_words_list.append(words[i].upper())

# Join words back into a sentence
final_words_strings = "".join(new_words_list)

print(f"Alternating words: {final_words_strings}")