#!/usr/bin/env python3
"""Write the entry line for the make.fun washing-machine competition.

The program writes exactly one line of text to /output/entry.txt: the
washing machine's own first-person excuse for eating one sock. The
output path is absolute because the grader may run this program from
any working directory. The asserts guard the competition gate, which
allows only 1-160 characters on a single line, with no quotation
marks wrapping the whole line and no title or explanation after it.
The rent framing gives the theft a motive the owner caused -- the
uncleaned filter -- and the monthly-payment threat turns a one-off
missing sock into a recurring consequence, which is the joke's sting.
"""

import os

EXCUSE = (
    "You never clean my filter, so I collected one grey sock as rent, "
    "and the other can tell the drawer that payments are now monthly."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    assert "\n" not in EXCUSE
    assert not (EXCUSE.startswith('"') and EXCUSE.endswith('"'))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
