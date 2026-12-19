"""Emit a one-line confession about terrible wedding-toast advice."""

import os

TOAST_REGRET_LINE = (
    "'Wing the toast, nerves are charming,' he said — I winged it, "
    "called the bride by his ex's name, and I'm banned from microphones."
)
MAX_TOAST_CHARS = 140


def validate_toast_confession(line: str) -> str:
    """Check the confession fits the contest shape before writing it."""
    assert 0 < len(line) <= MAX_TOAST_CHARS, "toast line exceeds 140 characters"
    assert "Wing the toast" in line, "the bad advice must be quoted"
    assert "ex's name" in line, "the concrete cost must stay in the line"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert all(ord(ch) >= 32 for ch in line), "no control characters allowed"
    assert line.endswith("microphones."), "the punishment must land last"
    return line


def deliver_microphone_ban() -> None:
    line = validate_toast_confession(TOAST_REGRET_LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        print(line)


if __name__ == "__main__":
    deliver_microphone_ban()
