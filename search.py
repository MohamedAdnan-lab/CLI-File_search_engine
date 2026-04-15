from pathlib import Path
import re

user_word = input("Enter your word: ")
search_word = user_word.lower().split()
if not search_word:
    print("Please enter your word.")
    exit()

count = 0
folder = Path(__file__).parent / "documents"
for file_path in folder.rglob("*.txt"):
    file_header_printed = False
    with open(file_path, "r") as f:
        for original_line in f:
            lowercase_line = original_line.lower()
            if all(word in lowercase_line for word in search_word):
                count += 1
                if not file_header_printed:
                    print(f"\n{file_path.name}")   # only prints once per file
                    file_header_printed = True
                highlight = original_line
                for word in search_word:
                    highlight = re.sub(
                        re.escape(word),
                        lambda match: f"**{match.group(0)}**",
                        highlight,
                        flags=re.IGNORECASE
                    )
                print(f"- {highlight.rstrip()}")
    if file_header_printed:
        print("-" * 40)        

if count == 0:
    print("No matches found")

else: 
    print(f"{count} line(s) matched your search")