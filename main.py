#!/usr/bin/env python3
"""Placard from 3026: write one deadpan museum wall card to /output/entry.txt.

The entry is a single sentence, 1-280 characters, explaining one ordinary
2026 household object - the rice cooker - to a reader in the year 3026, in
the flat, official voice of a real museum label.
"""

from pathlib import Path

ENTRY = (
    "Rice cooker, 2026: a lidded electric pot whose single lever, pressed down "
    "each morning, cooked the household's rice and then clicked itself up to "
    "'warm', where it sat glowing until someone remembered to serve it."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry length {len(text)} outside the 1-280 gate")
    # Exactly one sentence: a single terminal period, no other terminator.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "?" in text or "!" in text:
        raise ValueError("entry must be exactly one sentence")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
