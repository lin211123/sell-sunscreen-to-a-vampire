"""Sell Sunscreen to a Vampire entry.

Writes one line — the pitch that sells sunscreen to a vampire — to
/output/entry.txt, where the make.fun harness reads it. The text is
inside the competition gate of 1-199 UTF-8 characters.
"""

import os

ENTRY = "SPF 100: sparkle in daylight like a teen-romance vampire \u2014 same brooding stare, zero bursting into flames. Sun's out, fangs out."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        out_dir = "/output"
    except OSError:
        # Fall back to a local output folder when /output is not writable
        # (e.g. a developer running the entry on their own machine).
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
