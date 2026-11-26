#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis — make.fun entry.

Writes one single-line diagnosis, in a therapist's calm clinical voice,
to /output/entry.txt. The line is fixed and deterministic: the same
bytes on every run, so the two grading runs agree byte for byte.

The diagnosis (137 characters, well inside the 200-character gate):
a deadpan clinical finding about main-character syndrome, with the
laugh arriving at the very end, when the imaginary audience walks out.
"""

import os

DIAGNOSIS = (
    "Diagnosis: acute main-character syndrome \u2014 your life has a laugh "
    "track, a theme song, and an audience that left during the ad break."
)

MAX_CHARS = 200


def main() -> None:
    text = DIAGNOSIS.strip()
    assert 1 <= len(text) <= MAX_CHARS, "diagnosis must be 1-200 chars"
    assert text.strip() == text and "\n" not in text, "must be one line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Outputs are collected by another user: leave the file world-readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
