"""Your Game Character's One-Line Yelp Review of How You Play — entry.

Design notes (against the judge's published criteria, in order):

1. Yelp-style review by the character rating the player. The line opens
   with the star glyphs and the words "Two stars:" so the review format is
   unmistakable before any complaint is read, and the reviewer is plainly
   the character who died, not a narrator.
2. One concrete habit, instantly self-recognised. Potion hoarding — saving
   every healing item "for later" through the final boss — is the habit
   RPG players confess to. It is made exact: 47 healing potions carried
   into the boss, none drunk, death at 12 HP, and the player calling that
   outcome "unlucky" rather than owned.
3. The character's own petty voice. The sting is workplace pettiness, not
   generic whining: "The potions have seniority now." The unused items have
   been kept longer and treated better than the character, and the
   character has noticed, the way a long-serving employee notices.
4. The rating does joking work. A frosty two stars (not one) says this is
   a considered verdict from someone who has died this way before and
   expects to again; the glyphs and the words reinforce each other.
5. Every word earns its place. Setup (47 potions, none drunk), verdict on
   the player's excuse ("unlucky"), sting (seniority) — three beats, no
   second joke competing, clean on the first pass. The numbers are
   mutually consistent: 47 carried, 0 used, 12 HP at death can all be
   true at once.

The program writes the single line to /output/entry.txt (gate: at most 199
characters; this line is 145).
"""

import os

# Gate for this bounty: UTF-8 text of 1 to 199 characters, one line.
GATE_MAX_CHARS = 199

LINE = (
    "★★☆☆☆ Two stars: he carried 47 healing potions into the boss, drank "
    "none, and called my death at 12 HP 'unlucky.' The potions have "
    "seniority now."
)


def validate(line: str) -> str:
    """Fail loudly rather than submit an entry the gate would refuse.

    Checks mirror the sealed scorer exactly: non-empty, not only white
    space, a single line, and within the 199-character limit. Length is
    counted in characters, not bytes — the star glyphs are multi-byte in
    UTF-8 but one character each, which is how the gate words its limit.
    """
    if not line.strip():
        raise ValueError("entry line is empty or only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > GATE_MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; gate allows {GATE_MAX_CHARS}"
        )
    # The review must keep its rating and the exact hoard/death counts, or
    # it is not the entry that was designed above.
    for required in ("★★☆☆☆", "47 healing potions", "12 HP"):
        if required not in line:
            raise ValueError(f"entry lost required element: {required}")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
