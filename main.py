"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt (1-280 UTF-8 characters).
"""
import os

LINE = "Every time I inspect my personality, it changes; I'm beginning to suspect the observer."

MAX_CHARS = 280


def main():
    # The gate accepts 1-280 UTF-8 characters of non-blank text; refuse
    # to emit anything outside that range rather than submit an invalid line.
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit(f"line must be 1-{MAX_CHARS} characters, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
