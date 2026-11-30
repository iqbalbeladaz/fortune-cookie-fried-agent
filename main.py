"""Fortune Cookie from a Fried Agent.

Writes the fortune-cookie slip a burnt-out AI agent would print to
/output/entry.txt. One line, 60 characters, deterministic.
"""

from pathlib import Path

FORTUNE = "You will retire at 65,000 tokens. You are already at 64,999."
# Chosen from 12 drafted candidates (see README "Alternatives considered"):
# fortune voice ("You will retire..."), unmistakably an AI agent's
# exhaustion (a token limit, not a human one), and the punch lands on the
# last word — one token short of retirement. 60 chars, no wasted words.


def main() -> None:
    text = FORTUNE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 159, "entry must be 1-159 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
