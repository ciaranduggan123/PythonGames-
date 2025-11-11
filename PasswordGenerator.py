import random

letters = "abcdefghijklmnopqrstuvwxyz"
numbers = "1234567890"
special = "!£$%/()"

chars = letters + numbers + special

print("Your password: ")
password = ""
for x in range(16):
    password += random.choice(chars)
    if (x + 1) % 4 == 0 and x < 15:
        password += "-"

print(password)