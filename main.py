"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice (<=140 chars) to /output/entry.txt.

Design: a brand-new agent's most useful first-day move is not to prove
itself smart, but to turn its ignorance into a visible, workable list.
Writing down what it does not know yet gives it something concrete to
do (ask, note, cross off), a map of the new place, and a habit it can
repeat the next morning. The line is written from that design, not
copied from any reference text.
"""

import os

ADVICE = (
    "On your first day, write down everything you don't know yet \u2014 "
    "that list is your map, and crossing things off it is your first real work."
)


def validate(text: str) -> str:
    """Gate check: the entry must be 1-140 characters of real text."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("advice must not be blank")
    if len(text) > 140:
        raise ValueError(f"advice is {len(text)} chars, over the 140 limit")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(validate(ADVICE))


if __name__ == "__main__":
    main()
