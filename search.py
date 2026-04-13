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
        if all(word in lowercase_line for word in search_word):
            count += 1
            highlight = original_line
            for word in search_word:
                highlight = re.sub(
                    re.escape(word),
                    lambda match: f"**{match.group(0)}**",
                    highlight,
                    flags=re.IGNORECASE
                )
            print(highlight.rstrip())
        print(f"{count} word(s) were found")