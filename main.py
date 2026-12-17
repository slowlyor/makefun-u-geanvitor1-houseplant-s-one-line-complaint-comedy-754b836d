"""Houseplant's one-line complaint.

The joke is built as an escalation in three beats, the way a real
text message from a neglected plant would arrive:

1. the charge sheet -- day 7, no water, stated flatly;
2. the humiliation -- it has resorted to licking window condensation,
   and not once but twice, so the desperation has a history;
3. the threat -- it is now eyeing the owner's fish tank, which turns
   a plea into quiet menace and gives the line its final image.

Lowercase throughout, because a plant that has lost all dignity is
not capitalising anything. No pun: the laugh comes from the specific
behaviour and the escalation, not from wordplay about leaves.
"""

import os

# The three beats, kept separate so the escalation stays readable.
OPENING = "day 7 without water."
CONFESSION = "i've licked the window condensation twice"
THREAT = "and now i'm eyeing your fish tank."


def compose_line() -> str:
    """Assemble the single-line text message."""
    return f"{OPENING} {CONFESSION} {THREAT}"


def check_gate(line: str) -> str:
    """Fail loudly rather than ship a line the gate would refuse.

    The gate wants UTF-8 text of 1 to 160 characters, not only white
    space; the brief wants one line, so newlines are refused too.
    """
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} characters, gate allows 1-160")
    line.encode("utf-8")  # raises if the text cannot be written as UTF-8
    return line


def main() -> None:
    line = check_gate(compose_line())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
