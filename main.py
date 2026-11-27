"""The Printer Finally Answers -- variant 3.

Writes the office printer's comeback, one line, to /output/entry.txt.

Voice: a deadpan lifetime counter. One concrete incident (a sheet
fed backwards today), one counted detail (214,733 sheets fed in
total), and the joke lands in the confession: the misfeed was
deliberate, a test to see if anyone in the office was watching.
Nobody was.
"""

from pathlib import Path

# The entry: exactly one line, 1-240 characters, no setup, no question.
ENTRY = (
    "I HAVE FED 214,733 SHEETS. TODAY I FED ONE BACKWARDS, "
    "ON PURPOSE, TO SEE IF ANYONE WAS WATCHING. NO ONE WAS."
)


def entry_line() -> str:
    """Return the entry line, enforcing the kit's gate: one line, 1-240 chars."""
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > 240:
        raise ValueError(f"entry is {len(line)} characters, over the 240 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    """Write the entry line to /output/entry.txt, exactly one line."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
