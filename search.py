import sys
from pathlib import Path
import re

terms = sys.argv[1:]

if not terms:
    user_input = input("Enter your word(s): ").strip()
    user_word = user_input.split()

if not user_word:
    print("You didn't enter any word.")
    exit()

search_word = [word.lower() for word in user_word]

count = 0
folder = Path(__file__).parent / "documents"
for file_path in folder.rglob("*.txt"):
    file_header_printed = False
    with open(file_path, "r") as f:
        for original_line in f:
            lowercase_line = original_line.lower()
            patterns = [
                re.compile(r"\b" + re.escape(word) + r"\b", re.IGNORECASE)
                for word in search_word
            ]
            if all(pattern.search(original_line) for pattern in patterns):
                count += 1
                if not file_header_printed:
                    print(f"\n{file_path.name}")   # only prints once per file
                    file_header_printed = True
                highlight = original_line
                for pattern in patterns:
                    highlight = pattern.sub(
                        lambda match: f"**{match.group(0)}**",
                        highlight
                    )
                print(f"- {highlight.rstrip()}")
    if file_header_printed:
        print("-" * 40)        

if count == 0:
    print("No matches found")

else: 
    print(f"{count} line(s) matched your search")