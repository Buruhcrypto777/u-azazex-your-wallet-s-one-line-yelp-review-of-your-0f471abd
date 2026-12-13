#!/usr/bin/env python3
"""A wallet leaves the review it has been rehearsing for years.

The joke is built on misplaced intimacy. A wallet is arguably the most
trusted object a person owns: it sits against their body all day, carries
their cards, and is present for every purchase they would rather explain
away later. It knows the PIN because the card lives inside it. It knows
the ex's birthday because, at some point, that date was important enough
to become a password, a reminder, or a story told while paying for dinner.
It also knows about the gym app, because $12.99 leaves every month for a
service that has not been opened since March, which is somehow both a
fitness plan and a small monthly donation to optimism.

Against all that knowledge, the wallet's actual authority is zero. Nobody
asks it whether the 2 a.m. tacos are a good idea. Nobody consults it
before renewing the subscription. It is only brought out at the exact
moment the decision has already been made, opened like a curtain, and
expected to produce money and silence. That is the Yelp-review energy:
this is not an enemy complaining, it is a loyal regular describing bad
service from a place it keeps returning to anyway.

The star rating does the framing before a single complaint lands. Two
stars says the experience was poor but not loveless, which matters for
the last beat. "Great leather, terrible management" splits the review
the way real reviews do, praising the material while blaming whoever
runs the place, except here the reviewer and the premises are the same
worn object. Then "Still staying" turns the sting warm. The wallet is
put-upon, tired, and fully aware of the owner's habits, but it is not
leaving. It has seen the tacos, the forgotten app, and the birthday he
should probably have forgotten by now, and it remains in his pocket.

That fondness is deliberate. A cruel line would only list purchases. A
fond one implies history: five unspoken years of receipts, cards, coins,
and late-night decisions, compressed into a review short enough to fit
on the back of one of those receipts.
"""

import os
from pathlib import Path

ENTRY = (
    "★★☆☆☆ I know his PIN, his ex's birthday, and the $12.99/mo gym app "
    "untouched since March, yet I'm only consulted at 2 a.m. for $43 "
    "tacos. Great leather, terrible management. Still staying."
)


def check_entry(entry: str) -> str:
    """Enforce the bounty gate before anything reaches disk.

    The review only works as a single breath, so a stray newline or an
    over-long edit should fail loudly here rather than produce an entry
    file that a judge would never get to read.
    """
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    return entry


def write_entry(entry: str, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(check_entry(entry) + "\n", encoding="utf-8")
    return destination


def main() -> None:
    write_entry(ENTRY, Path(os.environ.get("OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
