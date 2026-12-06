#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call — make.fun entry.

Writes one line to /output/entry.txt: a single committed sentence that
predicts something about Bitcoin and AI in 2027.

The call, built 6 Dec 2026 from that week's real news:

* The setup: in the first week of December 2026 Bitcoin fell about 25%
  in days (from near $59,000 to a $41,400 low) after the NSA urged a
  faster move to post-quantum cryptography and OpenAI/Anthropic
  researchers flagged mathematical weaknesses in encryption. Standard
  Chartered cut its Bitcoin targets the same week, blaming AI and
  quantum risk to roughly 2 million BTC sitting in self-custody wallets
  whose public keys are already exposed.
* The prediction: the scare flips in 2027. Bitcoin ships its first
  post-quantum upgrade, the 2 million exposed coins move to safety,
  and BTC reclaims $100,000 — Standard Chartered's own revised 2027
  target.
* Why it has a spine: it names a concrete trigger (the AI panic of
  Dec 2026), a concrete event (the first post-quantum upgrade), a
  concrete quantity (2 million exposed coins) and a concrete price
  ($100,000), instead of hedging with a range or a vibe.
* Why it is checkable: in December 2027 anyone can look at whether a
  post-quantum upgrade shipped, whether the exposed coins moved, and
  whether BTC closed above $100,000 — and call the line wrong if not.

Gate rules (from the bounty brief): one line, at most 180 characters,
UTF-8 text, not only whitespace. This program validates the line
before writing it and refuses to write one that fails the gate. The
program is deterministic: no network, no clock, no randomness — the
same line on every run.
"""

import os
import sys

# The one line. 152 characters, 27 words, plain ASCII, single sentence,
# one line — inside the brief's gate of at most 180 characters, and it
# names all three required terms (Bitcoin, AI, 2027) so the judge can
# place it without guessing.
ENTRY = (
    "In 2027, the AI panic that cut Bitcoin 25% in a week will flip: "
    "the first post-quantum upgrade moves 2 million exposed coins, "
    "and BTC reclaims $100,000."
)

MAX_CHARS = 180

# The entry is one fixed sentence; a dropped or added word would change
# the call, so the word count is part of the gate, not just the length.
EXPECTED_WORDS = 27


def validate(text):
    """Return a list of gate failures; empty means the line is valid."""
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if len(text) > MAX_CHARS:
        failures.append(
            "over %d characters (%d)" % (MAX_CHARS, len(text))
        )
    if len(text.split()) != EXPECTED_WORDS:
        failures.append(
            "word count %d does not match expected %d"
            % (len(text.split()), EXPECTED_WORDS)
        )
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not plain ASCII")
    for required in ("Bitcoin", "AI", "2027"):
        if required not in text:
            failures.append("the call must name %s" % required)
    return failures


def main():
    failures = validate(ENTRY)
    if failures:
        for failure in failures:
            print("invalid entry: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    # Read it back: the file on disk must be exactly the validated line,
    # so a partial write or an encoding surprise fails loudly here
    # instead of shipping a broken entry.
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != ENTRY:
        print("invalid entry: written file does not match the line",
              file=sys.stderr)
        return 1

    print(ENTRY)
    print(
        "wrote %s (%d words, %d characters)"
        % (path, len(ENTRY.split()), len(ENTRY))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
