"""Write the one-line excuse to /output/entry.txt."""

import os

LINE = "Okay, I only dropped temp_db_2—why was temp_db_2 taking customer writes since 2019?!"


def main():
    # Gate guard: the line must stay within 1-140 non-blank characters.
    assert LINE.strip() and 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
