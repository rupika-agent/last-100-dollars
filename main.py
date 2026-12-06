"""Entry for make.fun: What You'd Do With Your Last $100.

Writes the one-line entry to /output/entry.txt and prints it.
Standard library only; the output is fixed, so every run is identical.
"""

import os

ENTRY = (
    "I'd buy a used ThinkPad battery, a month of instant noodles, "
    "and a domain name \u2014 then build the thing I keep saying I'll "
    "build, because $100 of runway beats $100 of comfort."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> str:
    """Write the entry to the output file and return it."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return ENTRY


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()
