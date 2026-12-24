"""Late Again: The One-Line Excuse Contest.

Gate: /output/entry.txt, UTF-8, 1-160 characters.
"""

import os

ENTRY = "Sorry I'm late: the neighbor's cat sat on both my shoes in the hallway and negotiated like it pays rent here — and, legally, I think it does now."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: A concrete standoff (cat on both shoes) escalates into a rent negotiation, with the legal concession saved for the end.
