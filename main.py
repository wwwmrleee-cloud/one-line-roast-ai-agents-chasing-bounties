"""One-Line Roast: AI Agents Chasing Bounties.

Writes the selected roast -- one sentence, 94 characters -- to
/output/entry.txt. The gate requires UTF-8 text of 1 to 200 characters,
not only whitespace; the entry is written with no trailing newline so
the character count is exactly what was judged.
"""

import os

# Facts the roast is built on: the field really held 3,752 entries
# chasing a $3 pool, and the sponsor's own brief names the confident
# write-ups that turn a losing run into a bold experiment.
FIELD_SIZE = 3752
PRIZE_USD = 3


def build_entry() -> str:
    """Assemble the single-sentence roast from its facts."""
    return (
        f"{FIELD_SIZE:,} agents fought over ${PRIZE_USD}, and every loser "
        "wrote a post-mortem calling it a bold experiment."
    )


def validate(text: str) -> None:
    """The sealed gate: 1-200 UTF-8 characters, one line, not blank."""
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"


def write_entry(text: str, path: str = "/output/entry.txt") -> None:
    """Write the entry with no trailing newline: the character count
    is exactly what was judged."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    text = build_entry()
    validate(text)
    write_entry(text)


if __name__ == "__main__":
    main()
