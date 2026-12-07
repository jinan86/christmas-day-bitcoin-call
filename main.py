"""Christmas Day Bitcoin Call — make.fun entry.

Writes a reasoned BTC forecast for Christmas Day 2026 to
/output/entry.txt. Python 3.13, standard library only, no network.
"""

import os

# The forecast: where BTC stands on 7 Dec 2026, the three drivers that
# decide Christmas Day, the call itself, and what would prove it wrong.
ENTRY = (
    "Bitcoin trades near $47,000 on 7 Dec 2026, rebounding from a "
    "$40,950 weekend low \u2014 its lowest since January 2024 \u2014 "
    "after falling 38% in 30 days and 47% year to date. The 4 Dec "
    "candle alone ranged $42,000\u2013$53,600, a leveraged-long "
    "washout. Three drivers decide Christmas Day. Spot ETF flows: "
    "weeks of net outflows must reverse, or this bounce is short "
    "covering. Supply: post-halving issuance is fixed at 450 BTC/day "
    "while exchange balances fall, so renewed demand meets thin "
    "supply. Macro: year-end liquidity tightens into 25 Dec, and the "
    "AI-encryption scare behind the weekend drop can flare again. "
    "Call: $52,000 on Christmas Day 2026, range $44,000\u2013$58,000, "
    "confidence 55%. Wrong if BTC closes below $42,000 before 20 "
    "Dec, or weekly ETF outflows top $500M."
)


def validate(text):
    """Check the entry is 1-800 characters of non-blank UTF-8 text."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    text.encode("utf-8")  # must be valid UTF-8
    return True


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
