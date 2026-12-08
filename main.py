#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention (entry 2).

Writes one compact, repeatable formula for AI Shorts to /output/entry.txt.
The formula names a hook template for the first two seconds, a caption system,
a second-by-second retention beat map, and the exact tool chain — applied beat
by beat to the example Short "I Let My AI Farm a Testnet While I Slept".
"""
import os

HOOK = "0-2s: alarm 06:00, 'I slept, my AI farmed \u2014 wallet up?' Loop: win or lose?"
CAPTIONS = "CAP: line caps, Montserrat, bottom, yellow $/times (money!)."
BEATS = (
    "BEATS: 02:00 buy/03:30 sell/05:00 dip, 20s 'one trade broke', "
    "24s balance, 28s 'tomorrow red?'"
)
TOOLS = "TOOLS: CapCut 9:16 30fps, 11Labs 1.1x, cut/3s."

# Sections joined in formula order: hook lock, caption lock, retention lock, tools.
ENTRY = " ".join([HOOK, CAPTIONS, BEATS, TOOLS])


def main():
    text = ENTRY
    encoded = text.encode("utf-8")
    assert 1 <= len(encoded) <= 280, f"entry must be 1-280 chars, got {len(encoded)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
