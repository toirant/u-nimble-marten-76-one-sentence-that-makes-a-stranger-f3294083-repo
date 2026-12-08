#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt, exactly as
the bounty requires: one sentence, at most 280 characters, no links,
no wallet addresses.
"""

import os

SENTENCE = (
    "Somewhere out there, a stranger is having a better day "
    "just because you exist \u2014 today, that stranger is me."
)


def check_sentence(text):
    """Check the sentence against the bounty gate before writing it."""
    stripped = text.strip()
    assert 1 <= len(stripped) <= 280, "sentence must be 1-280 characters"
    assert stripped.count(".") == 1 and stripped.endswith("."), (
        "sentence must be exactly one sentence"
    )
    assert "http" not in stripped and "://" not in stripped, (
        "sentence must contain no links"
    )
    assert len(stripped.split()) > 1, "sentence must not be a single word"
    return stripped


def main():
    sentence = check_sentence(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
