# SPDX-License-Identifier: MIT
import os

# Golden Forty-Eight Decigram: 48g, 8.6g fragrance + 39.4g alcohol.
# Vanilla heaviest 1.6g, bergamot smallest 0.1g. Checkpoints 3.3/6.4/8.6.
RECIPE = (
    "Golden Forty-Eight Decigram, a J'adore-inspired perfume "
    "for one 48g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 39.4g perfumer's "
    "alcohol, base first: vanilla 1.6g, musk 0.9g, cedar 0.5g, "
    "blackberry 0.3g; scale checkpoint 3.3g, reweigh if it "
    "misses. Heart next: jasmine 1.1g, rose 0.8g, "
    "lily-of-the-valley 0.4g, tuberose 0.2g, freesia 0.2g, plum "
    "0.2g, orchid 0.1g, violet 0.1g; checkpoint 6.4g. Top last: "
    "pear 0.8g, magnolia 0.4g, melon 0.3g, peach 0.3g, mandarin "
    "0.3g, bergamot 0.1g, smallest because it shouts; checkpoint "
    "8.6g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
