import random
import string

print("Password Generator")

length = int(input("Enter password length: "))

use_letters = input("Include letters? (y/n): ").lower() == 'y'
use_digits = input("Include number? (y/n): ").lower() == 'y'
use_symbol = input("Inlude symbols? (y/n); ").lower() == 'y'

characters = " "

if use_letters:
    characters += string.ascii_letters
if use_digits:
    characters += string.punchtuation
if use_symbol:
  characters += string.punctuation

if characters == "":
    print("you must be selected at least one charecters type!")
else:
    password = ' '.join(random.choice(characters) for _ in range(length))
    print("Generated Password:", password) 
