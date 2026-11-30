"""The Monday Excuse Line.

Writes one line, 160 characters or fewer, to /output/entry.txt:
an AI agent explaining why it cannot work on a Monday.
Pure standard library, deterministic, no network, no input.
"""

import os

LINE = "Monday caught me mid-update, so I'm currently a very confident toaster, not an employee."


def main() -> None:
    # The gate is 1-160 characters; fail loudly here rather than
    # shipping an invalid entry. No trailing newline: the line is
    # the whole entry, exactly as judged.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
