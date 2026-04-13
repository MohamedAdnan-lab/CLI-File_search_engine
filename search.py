import re

user_word = input("Enter your word: ")
search_word = user_word.lower().split()
if not search_word:
    print("Please enter your word.")
    exit()

count = 0
with open("test.txt", "r") as f:
    for original_line in f:
        lowercase_line = original_line.lower()