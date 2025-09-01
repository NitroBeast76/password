# Import the random module to help us pick random characters for the password
import random


def password_generator(character_length):
    """
    This function generates a random password of a given length.
    It uses letters, numbers, and special characters.
    It also prints a message about how strong the password is based on its length.
    """

    # Check if the input is a valid number
    if not isinstance(character_length, int):
        print("\nYou must input a valid number.")
        return
    # Password must be at least 1 character long
    if character_length < 1:
        print("\nPassword length must be at least 1.")
        return
    # Print a message about password strength
    if character_length <= 8:
        print("\nPassword Security is weak!!!")
    elif character_length <= 11:
        print("\nPassword Security is moderate!!!")
    elif character_length <= 13:
        print("\nPassword Security is strong!!!")
    elif character_length <= 15:
        print("\nPassword Security is very strong!!!")
    else:
        print("\nPassword Security is excellent!!!")

    # All possible characters for the password
    characters = "abcdefghijklmnopqrstuvwxyz1234567890_@!$&%#"

    # Create an empty list to store the password characters
    password_scrambled = []
    # Pick a random character for each position in the password
    for _ in range(character_length):
        picked = random.choice(characters)
        password_scrambled.append(picked)
    # Join the list into a single string
    password = "".join(password_scrambled)
    return password


# If you run this file directly, nothing will happen because the password is used by the Flask app.
