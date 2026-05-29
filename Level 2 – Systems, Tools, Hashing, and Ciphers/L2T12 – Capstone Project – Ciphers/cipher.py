def encode(message):
    encoded_message = ""

    for letter in message:
        if letter.isalpha():
            if letter.islower():
                # Shift lowercase letter by 15, wrap cyclically
                new_letter = chr((ord(letter) - ord('a') + 15) % 26 + ord('a'))
            else:
                # Shift uppercase letter by 15, wrap cyclically
                new_letter = chr((ord(letter) - ord('A') + 15) % 26 + ord('A'))
            encoded_message += new_letter
        else:
            # Spaces, punctuation stay the same
            encoded_message += letter

    return encoded_message


message = "I love eating meat!"
print(encode(message))