import sys
from pathlib import Path
import re

# 1. Get search terms (CLI or fallback)
terms = sys.argv[1:]

if not terms:
    user_input = input("Enter search word(s): ").strip()
    terms = user_input.split()

if not terms:
    print("You didn't enter any word.")
    exit()

# 2. Compile patterns once
patterns = [
    re.compile(r"\b" + re.escape(term) + r"\b", re.IGNORECASE)
    for term in terms
]

count = 0
folder = Path(__file__).parent / "documents"

# 3. Loop through files
for file_path in folder.rglob("*.txt"):
    file_header_printed = False

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:

            # 4. Check if ALL terms match
            if all(pattern.search(line) for pattern in patterns):
                count += 1

                if not file_header_printed:
                    print(f"\n{file_path.name}")
                    file_header_printed = True

                # 5. Highlight matches
                highlight = line
                for pattern in patterns:
                    highlight = pattern.sub(
                        lambda m: f"**{m.group(0)}**",
                        highlight
                    )

                print(f"- {highlight.strip()}")

    if file_header_printed:
        print("-" * 40)

# 6. Final output
if count == 0:
    print("No matches found")
else:
    print(f"{count} line(s) matched your search")