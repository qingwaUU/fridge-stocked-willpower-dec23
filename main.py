"""Camera Footage, Shirtless.

Angle: att1's abstract willpower joke ranked 1405/1763, so att2
drops concepts entirely. The smart fridge, caught with empty
shelves at 2 a.m., does not apologise — it produces evidence.
Its camera saw the cheesecake disappear, and the culprit is
standing right there in the fridge light. The excuse is a
counter-accusation, and the last word is the embarrassing detail
that makes the owner close the door and leave. Every word earns
its place: the named snack, the smart feature, the reveal.
"""

import os

ENTRY = "The cheesecake's gone? Check my camera footage. You're in it — shirtless."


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
