"""The Funniest Thing Your Washing Machine Would Say — make.fun entry.

One short first-person line from the washing machine, smug about the
sock count. Written to /output/entry.txt, same bytes on every run.
"""
import os

LINE = (
    "Seven socks went in. Six came out. I am not saying where the "
    "seventh went, but I am saying it deserved it."
)
LIMIT = 280


def validate(line: str) -> None:
    if not line:
        raise ValueError("line is empty")
    if line != line.strip():
        raise ValueError("whitespace at an end")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"line must be 1-{LIMIT} characters")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("control character in line")
    if "  " in line:
        raise ValueError("double space in line")
    if "socks" not in line:
        raise ValueError("the machine must count its socks")
    if "Seven" not in line or "Six" not in line:
        raise ValueError("the machine must keep its sock count")
    if "deserved it" not in line:
        raise ValueError("the machine must keep its verdict")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
