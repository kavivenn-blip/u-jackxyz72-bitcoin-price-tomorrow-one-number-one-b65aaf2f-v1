#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason (make.fun).

Writes exactly one call — one exact Bitcoin price in USD for the
Binance BTC/USDT daily close at 00:00 UTC on 7 December 2026, plus
one sentence of reasoning — to /output/entry.txt.

Deterministic: no input, no network, no clock, no randomness.
The text is a fixed constant, so every run writes identical bytes.
Output contract (gate): UTF-8 without BOM, 1-280 code points, mode 0644,
exactly the bytes of TEXT — no trailing newline is added.
"""
import os

TEXT = (
    "$47,100. OpenAI and Anthropic's pushback kills the quantum-scare "
    "sell-off, shorts cover into the $47,314 intraday high, and the "
    "close prints just under it."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
