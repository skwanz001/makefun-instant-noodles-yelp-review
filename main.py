"""One-line Yelp review, spoken by the instant noodles themselves.

Strategy: open with the star rating so it reads as a review at a glance,
stay in first person from inside the packet ("boiled me", "ate me"), and
stack only details from this one night -- the exact hour, the third packet
this week, eating straight from the pot, the assignment due at nine -- so
the final clause can land as a consequence instead of a loose gag.
"""

import os

# The turn: he talks like each 2am packet is a regrettable accident, but
# the 12-pack in his cupboard proves he planned the whole relationship.
LINE = (
    "★☆☆☆☆ He boiled me at 2:11am — third packet this week — "
    "ate me from the pot over an assignment due at nine, "
    "then whispered, 'We can't keep meeting like this.' "
    "Sir, you bought the 12-pack."
)


# Refinement notes: "2:11am" beats a round "2am" because a packet that was
# boiled awake would remember the exact minute; "Sir" gives the noodle a
# dry, put-upon Yelp-reviewer voice for the payoff without a second joke.
# The guard below keeps the gate honest: one line, at most 199 characters.
assert "\n" not in LINE and 1 <= len(LINE) <= 199, len(LINE)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
