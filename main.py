"""Cold-email subject-line formula entry.

Writes one reusable fill-in formula plus one filled example to
/output/entry.txt. Deterministic: the same text on every run.
"""

import os

# Revision after winner research: a bare count proved nothing, so the
# formula now forces a count/total leak at a named step on a named day,
# peer proof with the recovered amount and days inside the same line,
# and a minutes-sized fix as the low-risk ask. 39 words, under 280 chars.
ENTRY = (
    "Formula: [Name], [count/total] [buyers] quit [company]'s [step] [day]"
    " — [peer] recovered [amount/days]; want the [minutes]-minute fix?\n"
    "Example: Maya, 14 of 61 buyers quit Northwind's payment page last Tuesday"
    " — Bloom recovered $2,317 in 6 days; want the 9-minute fix?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
