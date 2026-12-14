#!/usr/bin/env python3
"""Tiny Holiday for Today — Harmattan Dust Day.

Writes one tiny invented holiday — a name plus a one-line way to
celebrate it, at most 140 characters — to /output/entry.txt.
"""

import os

ENTRY = (
    "Harmattan Dust Day — write a wish in the dust on a window "
    "and let the dry wind carry it away."
)


def main() -> None:
    # The gate: UTF-8 text of 1 to 140 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # The grader reads entry.txt as another user (uid 65534), so the
    # file must be world-readable. A plain open() on this VM leaves
    # mode 0660 (umask 007); chmod explicitly. Never chmod /output.
    os.chmod(entry_path, 0o644)

    # Verify the write round-tripped: what is on disk must be exactly
    # what we intended, so a partial write or encoding slip fails loudly
    # here instead of shipping a corrupt entry to the judge.
    with open(entry_path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"

    # Confirm what we wrote: length, bytes and mode, for the run log.
    size = os.path.getsize(entry_path)
    mode = oct(os.stat(entry_path).st_mode & 0o777)
    print(f"wrote {size} bytes ({len(ENTRY)} chars), mode {mode}: {ENTRY}")


if __name__ == "__main__":
    main()
