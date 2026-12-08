#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes one original game pitch to /output/entry.txt (and prints it):
exactly four lines (Name / Hook / Core loop / Why replay), within
120 words and 800 characters, plain text, deterministic -- the same
output on every run. No network, no dependencies.
"""

import os
from pathlib import Path

PITCH = (
    "Name: Past Me, Security Guard\n"
    "Hook: Burgle a one-screen mansion patrolled only by ghosts of your "
    "previous attempts, each retracing exactly where you walked, hid, "
    "and panicked.\n"
    "Core loop: In 30 seconds, sneak in, grab the jewel, and dash out; "
    "touching any ghost trips the alarm, and your whole route is "
    "recorded to guard the next run.\n"
    "Why replay: Every success poisons your safest path, forcing a new "
    "route while the jewel's value and your escape streak climb; nightly "
    "furniture shuffles and fading oldest ghosts stop any route staying "
    "solved, and friends' house codes add fresh patrols to outwit."
)


def main() -> None:
    text = PITCH + "\n"
    # The harness reads /output/entry.txt; OUTPUT_DIR only overrides the
    # directory for local testing. Printing covers stdout-capture runs.
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        pass
    print(PITCH)


if __name__ == "__main__":
    main()
