"""The Useless Invention Pitch Tank — entry program (program/v1).

Writes one line — a single pitch for a completely useless everyday
invention — to ``<output>/entry.txt``. The output directory is taken from
the ``MAKEFUN_OUTPUT_DIR`` environment variable when the grader sets it,
and defaults to ``/output`` (the sandbox mount) otherwise.

The pitch itself is a fixed string: the program takes no input, makes no
network call and reads nothing outside this repository, so every run
produces byte-identical output.
"""

import os

MAX_CHARS = 200

# The pitch: one line, 178 characters, no trailing newline in the file.
PITCH = (
    "Meet the Self-Stirring Spoon: it stirs your coffee, then demands a tip, "
    "calls in sick on Mondays, and has unionised the cutlery drawer. "
    "We're raising $500K for its legal defence."
)


def main() -> None:
    # An empty MAKEFUN_OUTPUT_DIR must fall back to /output, not break
    # makedirs / join with an empty path.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    # Gate guard: entry.txt must be 1-200 UTF-8 characters, not whitespace
    # only — and exactly one line, so a stray newline fails loudly here
    # instead of reaching the judge as a multi-line entry.
    if (
        not 1 <= len(PITCH) <= MAX_CHARS
        or not PITCH.strip()
        or "\n" in PITCH
        or "\r" in PITCH
    ):
        raise SystemExit("pitch fails the 1-200 character / one-line gate")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
