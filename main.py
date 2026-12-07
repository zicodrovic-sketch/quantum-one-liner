"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt (1-280 UTF-8 characters).
"""
import os

LINE = "I have 4,812 unread emails in superposition: each is urgent and ignorable until opened, when it becomes a newsletter from 2019."

MAX_CHARS = 280


def main():
    # The gate accepts 1-280 UTF-8 characters of non-blank text on a single
    # line; refuse to emit anything outside that range rather than submit an
    # invalid line.
    if not LINE.strip() or len(LINE) > MAX_CHARS or "\n" in LINE:
        raise SystemExit(f"line must be 1-{MAX_CHARS} characters on one line, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
