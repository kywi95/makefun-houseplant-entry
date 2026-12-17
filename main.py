"""Houseplant's One-Line Complaint: Comedy Sprint — entry program.

Writes the one-line complaint (1-160 characters) to
/output/entry.txt, where the bounty gate reads it. /output is
created if needed.

Seven days. The dust has a name now. The plant's will turns
neglect into an inheritance nobody asked for.
"""

import os

ENTRY = (
    "Day seven without water. I've written my will and left you "
    "the dust — it was always really yours anyway."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
