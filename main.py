"""One bold line: crypto and AI predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to entry.txt.

The line: bitcoin breaks $150,000 in 2027 once AI agents start paying each
other in sats -- the machines adopt sound money before humans finish
debating it. Anchored on the live price at build time: BTC about $47,131
(Coinbase/CoinGecko, 8 Dec 2026, 07:31 WIB), so $150,000 is roughly a
3.2x move driven by machine-to-machine demand, not human speculation.

Standard library only. No network. Deterministic output.
"""

import os

LINE = (
    "Bitcoin breaks $150,000 in 2027 when AI agents start paying each "
    "other in sats \u2014 the machines adopt sound money before humans "
    "finish debating it."
)


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
