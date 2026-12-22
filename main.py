"""One text from an empty mug at 3 PM (<=160 chars) to /output/entry.txt."""
import os

# v2 (final): add the intern's oat latte as the jealousy trigger.
LINE = (
    "3:07 PM. It's me, your mug. Empty since the standup, the intern's "
    "oat latte is RIGHT there, and I did not survive the dishwasher "
    "for this. Refill me."
)

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
