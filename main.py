"""Worth It, Still Crunching.

Angle: attempt 2's camera-footage counter-accusation ranked
69/2417, so attempt 3 stays in the receipts family but changes
the evidence. This fridge does not need footage: it texted the
owner a removal alert, and the owner confessed by reply. The
excuse is airtight because the culprit wrote it himself, and
the last two words catch him mid-bite, still standing in the
fridge light. Named food, timestamp, quoted confession, crunch:
seventy-four characters, eleven words, nothing left to deny.
"""

import os

ENTRY = 'I texted "pickles removed, 2:09." You replied "worth it," still crunching.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 100, f"entry length: {len(ENTRY)} chars"
    assert len(ENTRY.split()) < 15, f"too many words: {len(ENTRY.split())}"
    assert "\n" not in ENTRY, "entry must be a single line"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")

    print(ENTRY)
    print(f"{len(ENTRY)} chars, {len(ENTRY.split())} words -> {out_path}")


if __name__ == "__main__":
    main()
