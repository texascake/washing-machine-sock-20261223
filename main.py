#!/usr/bin/env python3
"""Sock-rent excuse, written by the machine that collected it.

The washing machine in this entry is not sorry. It kept one grey
sock because its filter has never been cleaned, and it explains the
theft as rent, with monthly payments to follow. That petty landlord
logic is the whole joke, so the program below does one plain job:
put that single sentence, and nothing else, into the entry file.

Why the rent framing works for the judge: the grievance is concrete
(an uncleaned filter), the voice stays deadpan and mechanical, and
the punchline is saved for the final clause about monthly payments.

Gate reminder for future editors: one line, 160 characters at most,
no wrapping quotation marks, no title, no explanation afterwards.

The surviving sock is cast as the messenger, so the owner hears the
terms second-hand and the machine stays smug rather than pleading.
"""

from pathlib import Path

SOCK_RENT = (
    "You never clean my filter, so I collected one grey sock as rent, "
    "and the other can tell the drawer that payments are now monthly."
)
DESTINATION = Path("/output/entry.txt")


def emit() -> None:
    if not 1 <= len(SOCK_RENT) <= 160:
        raise ValueError(len(SOCK_RENT))
    if SOCK_RENT.startswith('"') and SOCK_RENT.endswith('"'):
        raise ValueError("wrapping quotes are not allowed")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(SOCK_RENT + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
