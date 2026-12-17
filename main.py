#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument.

Writes /output/entry.txt: one message of 25 words or fewer designed to
end a heated group chat in a single reply.
The gate is UTF-8 text of 1 to 280 characters.
"""

import os

ENTRY = (
    "Official ruling: next person to type buys snacks for everyone; "
    "argument adjourned until dessert."
)


def validate(text):
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if "\n" in text.strip():
        raise ValueError("entry must be a single message line")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    text.encode("utf-8")
    return text


def main():
    validate(ENTRY)
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    with open(target, encoding="utf-8") as fh:
        validate(fh.read())
    print(f"wrote {len(ENTRY)} characters, {len(ENTRY.split())} words to {target}")


if __name__ == "__main__":
    main()
