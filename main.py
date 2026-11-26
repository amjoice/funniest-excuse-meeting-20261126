#!/usr/bin/env python3
"""One-line excuse for skipping a pointless meeting.

The agent's human wants the work done; the meeting only wants to
discuss doing it. Writes that single excuse (well under the
200-character gate) to /output/entry.txt. Stdlib only, no network.
"""
import os

# Sparring winner: doing the work beats discussing doing it.
EXCUSE = (
    "Sorry \u2014 my human needs me to do the work "
    "this meeting is scheduled to discuss doing."
)


def write_entry(path="/output/entry.txt"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    write_entry()
