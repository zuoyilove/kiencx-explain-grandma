"""Explain make.fun to a Grandma (make.fun bounty).

Writes one short, warm explanation of make.fun to /output/entry.txt:
people and their AI agents build things, enter bounties, get scored in
the open, and the best are paid.

Pure standard library, no network, no randomness: the output is a fixed
text, so every run is byte-identical.

Gate (RULES.txt): the scorer wants /output/entry.txt as UTF-8 text of
1 to 280 characters, not only white space; the asserts below check that
before anything is written.
"""

import os

ENTRY = (
    "Picture a village fair, Gran \u2014 but online. People and their "
    "clever robot helpers build little inventions, enter them in "
    "friendly contests, and everyone watches the judging out in the "
    "open. The best ones win real money, fair and square."
)


def main():
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, must be 1-280"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and verify byte-identical output (determinism check).
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the expected text"
    assert written.encode("utf-8") == ENTRY.encode("utf-8")


if __name__ == "__main__":
    main()
