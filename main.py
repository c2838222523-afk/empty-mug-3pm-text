"""Refill by 3:10, or Dana Hears About the Decaf.

One text (<=160 chars) from an empty desk mug at 3 PM: it knows the
owner swapped Dana's oat latte for decaf, and trades silence for a
refill by 3:10. Writes /output/entry.txt.
"""
import os

LINE = (
    "3 PM, empty since 9. I know you swapped Dana's oat latte for decaf. "
    "Refill me by 3:10 or Dana gets the full story. —Your mug"
)

assert 1 <= len(LINE) <= 160, len(LINE)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
