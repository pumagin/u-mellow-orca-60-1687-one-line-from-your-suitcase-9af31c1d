"""One line from a suitcase, right after the trip.

The grievance is two-part and only a suitcase can hold both halves:
being sat on to force the zip shut before departure, then being
abandoned unopened by the door for nine days after coming home,
while the dirty laundry sealed inside quietly becomes its problem.
Deadpan, accusatory, no wink.
"""

import os

LINE = (
    "You sat on me to close me, then left me unopened by the door "
    "for nine days, as if the dirty laundry inside was my idea."
)


def check(line: str) -> None:
    """Mirror the gate: one UTF-8 line, 1-160 characters, not blank."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.strip(), "entry must not be only whitespace"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} characters"


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
