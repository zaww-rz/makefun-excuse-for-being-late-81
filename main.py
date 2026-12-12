"""Entry for the funniest one-line excuse for being late.

The joke: a cat sitting on your shoes turns you, legally, into
furniture. Short, visual, and instantly relatable to cat owners.
"""

import os

# Revision note: "legally" is the twist word — it reframes a cute
# cat moment as a binding obligation no reasonable boss can argue.
ENTRY = (
    "I was ready at eight; then my cat sat on my shoes and, "
    "legally, I was furniture until she moved."
)


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
