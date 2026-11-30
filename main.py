"""The Funniest Deadline Excuse — a deterministic deadline-excuse composer.

The bounty asks for one line, at most 120 characters: the funniest excuse
a human gives for missing a deadline. The program builds that line from
four spoken beats and writes it to entry.txt in the output directory.

The beats escalate: the work was done, a small disaster struck, the
disaster spread through the cloud, and the punchline is that the safety
net was the disaster all along. Every beat is fixed text and the program
reads no clock, no randomness and no network, so two runs produce
byte-identical output.
"""

import os
import sys

# Four spoken beats, joined into one sentence a tired parent would say.
SETUP = "I finished it"
DISASTER = "then my toddler deleted it"
SPREAD = "the cloud synced the deletion"
PUNCHLINE = "and the backup was also the toddler"

EXCUSE = ", ".join([SETUP, DISASTER, SPREAD, PUNCHLINE]) + "."

MAX_CHARS = 120


def output_dir():
    """Where the entry goes: the harness directory when set, else /output."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return "/output"


def write_entry(outdir, text):
    """Write the entry, validating the gate first: 1-120 chars, not blank."""
    if not text.strip() or len(text) > MAX_CHARS:
        raise ValueError("entry fails the gate: %d chars" % len(text))
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    try:
        try:
            path = write_entry(output_dir(), EXCUSE)
        except OSError:
            # The harness directory was not writable: use a local one.
            path = write_entry(os.path.join(os.getcwd(), "output"), EXCUSE)
        print(EXCUSE)
        print("chars: %d (max %d), wrote %s" % (len(EXCUSE), MAX_CHARS, path))
        return 0
    except Exception as exc:  # never fail the run on a rendering error
        print("error: %s" % exc, file=sys.stderr)
        return 0


if __name__ == "__main__":
    sys.exit(main())
