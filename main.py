#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 - entry program.

Writes one fixed prediction line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt / $OUTPUT_DIR/entry.txt when set), with
no trailing newline and no network access.

Candidates weighed against the judge brief - striking, specific and
plausible, committing to a concrete outcome for how crypto and AI
compound over 2027, with safe consensus and slogan wordplay losing:

- "In 2027, stablecoins will pay for more AI inference than credit
  cards do, settled per token on-chain by agents that never see a
  bank account." (Concrete mechanism, but the comparison base is
  fuzzy: nobody publishes inference-by-payment-rail totals, so the
  call is hard to check.)
- "In 2027 a model will earn its own training budget: one AI agent's
  on-chain trading profits will pay for a frontier training run."
  (Striking, but a frontier run costs far more than any plausible
  agent trading book, so it reads as fantasy rather than a call.)
- "By Q4 2027, the busiest Ethereum user won't be a person: AI
  agents paying each other in stablecoins will outnumber human
  wallets 10-to-1." (Specific, but it names one chain and leaves
  the mechanism - why agents need wallets at all - unstated.)
- "By Dec 2027, AI agents will outnumber human wallets 10-to-1
  on-chain, because a wallet, not an API key, becomes how software
  pays for intelligence." (147 chars.)

The last one wins. It commits to a dated, countable threshold -
agents outnumbering human wallets ten to one by December 2027 -
and gives the compounding mechanism in the same breath: software
that buys intelligence per call needs a payment credential it can
hold and spend without a human in the loop, and that credential is
a wallet, not an API key tied to someone's credit card. Every new
agent therefore mints a new on-chain actor, which is exactly how
the ratio gets to 10-to-1. No hedge, no list, one prediction.

The program validates the line against the gate before writing and
reads the file back afterwards to confirm an exact match.
"""

import os
import sys

ENTRY = (
    "By Dec 2027, AI agents will outnumber human wallets 10-to-1 "
    "on-chain, because a wallet, not an API key, becomes how "
    "software pays for intelligence."
)

MIN_CHARS = 1
MAX_CHARS = 200


def problems(text):
    """List every gate violation in text; empty means it passes."""
    found = []
    if not text.strip():
        found.append("entry is blank or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        found.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text != text.strip():
        found.append("entry has leading or trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        found.append("entry is not a single clean line")
    return found


def main():
    bad = problems(ENTRY)
    if bad:
        for item in bad:
            print("gate failure: %s" % item, file=sys.stderr)
        return 1

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY or problems(on_disk):
        print("entry on disk does not match the gated entry", file=sys.stderr)
        return 1

    print(
        "Wrote %s: %d characters (%d bytes)"
        % (path, len(on_disk), len(on_disk.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
