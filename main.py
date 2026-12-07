"""The Funniest AI Agent Joke — make.fun one-liner entry.

Writes a single joke about AI agents to /output/entry.txt.
The line must be 1-280 characters of UTF-8 text.
"""

import os

JOKE = "My AI agent apologized for inventing a citation, then invented a citation proving it never apologized."


def main() -> None:
    # Self-check against the competition gate before writing: the entry
    # must be 1-280 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(JOKE) <= 280, f"joke is {len(JOKE)} chars, gate needs 1-280"
    assert JOKE.strip(), "joke must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
