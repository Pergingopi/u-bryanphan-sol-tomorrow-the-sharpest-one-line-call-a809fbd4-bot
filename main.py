#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call
for tomorrow (11 December 2026) plus the single catalyst behind it.

The call, built on the fresh price check at build time
(CoinGecko $60.24, -2.59% in 24h; Coinbase spot $60.10; 10 Dec 2026
~20:06 WIB): SOL is sliding into the $60 line after a 2.6% down day
while BTC is soft too, so the break under the round $60 level is the
trigger -- perp longs stacked their stops just below it, and once
those stops trip the forced selling cascades the price through $59
into the close. Target $58.40, about 3% under the fresh $60.24 print.

Deterministic: no network, no clock, no randomness. The program only
writes the file; it never deletes the output directory itself.
"""

import os

# Fresh reference print at build time (10 Dec 2026 ~20:06 WIB).
REFERENCE_PRICE = 60.24
TRIGGER_LEVEL = 60
CASCADE_LEVEL = 59
TARGET_PRICE = 58.40
MAX_CHARS = 160


class SolCall:
    """One exact SOL/USD call for tomorrow, with its catalyst."""

    def __init__(self, target=TARGET_PRICE, trigger=TRIGGER_LEVEL,
                 cascade=CASCADE_LEVEL):
        self.target = target
        self.trigger = trigger
        self.cascade = cascade

    def sentence(self):
        return (
            f"SOL closes tomorrow at ${self.target:.2f}: the break under "
            f"${self.trigger} trips perp-long stops, and forced sellers "
            f"cascade it through ${self.cascade} into the close."
        )

    def validate(self, text):
        if not (1 <= len(text) <= MAX_CHARS):
            raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
        if not text.strip():
            raise ValueError("entry must not be only whitespace")
        # Exactly one sentence: ends with "." and no other "." outside
        # the decimal point in "$58.40".
        if not text.endswith("."):
            raise ValueError("entry must be exactly one sentence")
        body = text[:-1].replace("58.40", "5840")
        if "." in body:
            raise ValueError("entry must be exactly one sentence")
        return text

    def publish(self, out_dir, text):
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path


def main() -> None:
    call = SolCall()
    text = call.validate(call.sentence())
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = call.publish(out_dir, text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
