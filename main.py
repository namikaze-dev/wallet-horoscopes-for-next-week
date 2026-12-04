#!/usr/bin/env python3
"""make.fun entry: Wallet Horoscopes for Next Week.

Writes one line to /output/entry.txt: a single-line horoscope
forecasting the week ahead for a crypto wallet (20 words).

The joke reads the stars for a wallet instead of a person:
Mercury retrograde is blamed for punishing gas fees, and the
horoscope predicts the classic degen arc — aping a coin at the
top, panic-selling the bottom, then dressing the whole loss
up as research. The wallet's fate is written in the charts,
and the charts are never kind.
"""

# The horoscope itself: retrograde punishes the gas fees, the
# wallet apes the top, sells the bottom, and calls it research.
TEXT = "Retrograde hits your gas fees: you will ape a coin at the top, sell the bottom, and call it 'research.'"


def main() -> None:
    import os

    assert len(TEXT.split()) <= 20, "entry must be at most 20 words"
    assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
