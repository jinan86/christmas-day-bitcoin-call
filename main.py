import os

ENTRY = """Bitcoin trades near $47,000 on 7 Dec 2026, rebounding from a $40,950 weekend low — its lowest since January 2024 — after falling 38% in 30 days and 47% year to date. The 4 Dec candle alone ranged $42,000–$53,600, a leveraged-long washout. Three drivers decide Christmas Day. Spot ETF flows: weeks of net outflows must reverse, or this bounce is short covering. Supply: post-halving issuance is fixed at 450 BTC/day while exchange balances fall, so renewed demand meets thin supply. Macro: year-end liquidity tightens into 25 Dec, and the AI-encryption scare behind the weekend drop can flare again. Call: $52,000 on Christmas Day 2026, range $44,000–$58,000, confidence 55%. Wrong if BTC closes below $42,000 before 20 Dec, or weekly ETF outflows top $500M."""


def validate():
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        text = f.read()
    assert 1 <= len(text) <= 800, "entry length out of range"
    assert "$52,000" in text, "missing price call"
    assert "Christmas Day" in text, "missing Christmas Day"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    validate()


if __name__ == "__main__":
    main()
