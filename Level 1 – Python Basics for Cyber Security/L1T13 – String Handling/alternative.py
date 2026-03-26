# Task 1

# User input
text = input("Enter a string/text: ")
alternate_chars = ""

for i in range(len(text)):
    if i % 2 == 0:
        alternate_chars += text[i].upper()   # even index in uppercase
    else:
        alternate_chars += text[i].lower()   # odd index in lowercase

print(alternate_chars)

words = text.split()   # split into words
alt_words = []

for i in range(len(words)):
    if i % 2 == 0:
        alt_words.append(words[i].lower())   # even index in lowercase
    else:
        alt_words.append(words[i].upper())   # odd index in uppercase

# joining words back into sentence
print(" ".join(alt_words))

