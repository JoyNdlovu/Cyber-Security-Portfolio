import bcrypt

def hash_password(password):
    encode_password = password.encode("utf-8")

    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(encode_password, salt)

    return hashed

user_password = input("Enter a password to hash: ")
hashed_password = hash_password(user_password)
print(f"Hashed password: {hashed_password}")
