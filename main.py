"""A short letter to a friend after their first crypto mistake."""

import os

LETTER = (
    "Hey. I know that sick, hollow feeling — staring at the red number, "
    "replaying the click, wishing you could reach back ten minutes and "
    "stop your own hand. I've been there; almost everyone honest in "
    "crypto has. Here's the one lesson that actually saved me: never put "
    "in money you need to feel okay tomorrow. Size it so a total loss is "
    "a bad week, not a bad year, and the panic loses its grip. You didn't "
    "fail some test of intelligence — you paid tuition, same as me. Rest, "
    "don't revenge-trade tonight, and when you're ready we'll look at it "
    "together, slowly. You're still in the game, and so am I. "
    "— your friend"
)


def main() -> None:
    # Warmth first, inside the 700-character cap.
    assert 1 <= len(LETTER) <= 700, len(LETTER)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
