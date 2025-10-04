import random

# Some characters to use in the password
characters = "abcdefghijklmnopqrstuvwxyz1234567890"

# Set the password length
length = 8

# Make an empty password
password = ""

# Repeat and add random characters
for i in range(length):
    password += random.choice(characters)

# Show the password
print("Your password is:", password)