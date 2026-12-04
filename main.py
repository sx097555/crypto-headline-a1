#!/usr/bin/env python3
"""The Headline From Crypto's Last Day entry for make.fun.

Writes a single newspaper headline to /output/entry.txt (1-200 chars).

The headline: an obituary for Bitcoin, 2009-2026, dead at 17 after a
long illness, with 'HODL' listed as next of kin. It reads like a real
newspaper death notice, it is unmistakably about crypto's final day,
and the punchline turns the community's own slogan into the mourner.
One line only, no explanation, no second sentence.
"""

import os

ENTRY = (
    "BITCOIN, 2009-2026: COIN DIES AT 17 AFTER LONG ILLNESS; "
    "'HODL' LISTED AS NEXT OF KIN"
)


def main() -> None:
    # Competition gate: /output/entry.txt must be 1-200 chars of UTF-8 text.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    # Competition rule: exactly one line, no explanation attached.
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
