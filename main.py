"""Phone Dies at 1%: One-Line Joke Contest (max 140 characters).

Selection notes. Candidates considered and why they lost:
- A horror-movie jump-scare line described fear, not the bargaining.
- An air-traffic-controller line was clever but nobody feels it.
- A goldfish-apology line wandered away from the charger hunt.
- A goodbye-text line is the example the brief itself hands out.
- A darkness-negotiation line had voice but no concrete stakes.
Winner: the phone as hostage-taker, photos as hostages, and the
charger as the one negotiator who cannot be found. Everyone has
lived the exact panic of protecting unsaved photos at one percent
while the cable hides in a bag pocket. The turn reframes dying as
extortion, which is how that last percent honestly behaves.
Tight enough to land in one breath, specific enough to sting.
"""

import os

LINE = (
    "My phone at 1% is not dying, it's holding my photos hostage "
    "and the charger is the only negotiator I can't find."
)


def main() -> None:
    # Gate: one joke line, 1-140 characters, lands in one breath.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and "1%" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
