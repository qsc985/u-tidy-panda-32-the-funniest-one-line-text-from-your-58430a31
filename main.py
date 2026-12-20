"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Writes one line (1-139 characters) to entry.txt in the output
directory: the text an alarm clock would send after the fifth snooze.
Pure Python 3 standard library, no inputs.
"""

import os

# The clock does the snooze arithmetic out loud: 45 minutes spent
# buying nine minutes at a time, the blanket still winning, and the
# only thing left on the schedule is the traffic lie for the 9am.
LINE = (
    "Snooze five. You've spent 45 minutes buying nine minutes at a "
    "time and the blanket still won. Go tell your 9am it was traffic."
)

assert 1 <= len(LINE) <= 139, len(LINE)
assert "\n" not in LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
