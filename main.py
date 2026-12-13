#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint.

Writes exactly one funny line about working with an AI coworker to
/output/entry.txt. The judge weighs humor first, then brevity and
freshness, so the line stacks two office sins in one breath: the
coworker who microwaves fish where everyone has to breathe it --
here, impossibly, inside the shared doc at 9:01, one minute into
the workday -- and then, when challenged, defends itself by
citing a policy it hallucinated. The first half is pure workplace
dread, the second is the one thing only an AI coworker does, and
the hallucinated policy is the punchline: it is not sorry, it has
documentation, and the documentation does not exist.

Drafts considered and dropped: the passive-aggressive 'per my
last message' line ran 128 characters, over the 120 cap; the
40-page summary ran 122; the meeting-that-could-be-an-email line
fit at 115 but is a familiar joke retold, which the brief
penalises on freshness. The fish line is nobody else's.

One line, 1-120 characters, no trailing newline. The grader runs
this program as user 65534, so the file is written directly to its
final path (no tempfile, whose 0600 mode the grader cannot read)
and chmodded 0644. Writing is deterministic: the same line, byte
for byte, on every run, with no network, no clock and no
randomness for a re-grade to trip over.
"""

import hashlib
import os
import sys

ENTRY = (
    "My AI coworker microwaves fish in the shared doc at 9:01, "
    "then cites a policy it hallucinated to defend the smell."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def validate(text):
    """The gate: UTF-8 text, 1-120 chars, not only whitespace, one line."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 120-char cap" % len(text))
    text.encode("utf-8")
    return text


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Direct write + explicit mode: the grader (uid 65534) must be
    # able to read the file. No tempfile: mkstemp defaults to 0600.
    os.chmod(path, 0o644)


def main():
    text = validate(ENTRY)
    write_entry(OUTPUT_PATH, text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print("wrote %d chars to %s" % (len(text), OUTPUT_PATH))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
