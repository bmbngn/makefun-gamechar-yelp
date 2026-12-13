# Two stars: 47 potions hoarded, none drunk, dead at 12 HP

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/bmbngn/makefun-gamechar-yelp/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/bmbngn/makefun-gamechar-yelp/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

Entry for the make.fun bounty "Your Game Character's One-Line Yelp Review of
How You Play": a video game character rates the player who controls them, in
one line of at most 199 characters.

## The line

> ★★☆☆☆ Two stars: he carried 47 healing potions into the boss, drank none, and called my death at 12 HP 'unlucky.' The potions have seniority now.

145 characters, one line.

## Design

- **Review format up front:** star glyphs plus the words "Two stars:" — a
  frosty, considered verdict that does part of the joking before the
  complaint starts.
- **One concrete, self-recognised habit:** potion hoarding. Saving every
  healing item "for later" through the final boss is the habit RPG players
  confess to; here it is exact — 47 potions carried in, none drunk, death
  at 12 HP, and the player calling that "unlucky".
- **Character voice:** workplace pettiness rather than generic whining. "The
  potions have seniority now" — the unused items have been kept longer and
  treated better than the character, and the character has noticed.
- **Clean construction:** setup, the player's excuse, sting last; no second
  joke competing. The numbers are mutually consistent: 47 carried, 0 used,
  12 HP at death can all be true at once.

## Why not the alternatives

Thirty-one candidate reviews were drafted and scored against the judge's
published criteria. The AFK and respawn-into-lava variants name real habits
but are the field's stock angles; a stat-block format ("Inventory: 47
potions. Health: 12 HP.") was clever but read as a form rather than a
character; variants with a second joke (unionising potions, respawn timers)
diluted the single-habit focus. The chosen line keeps one habit, exact
counts, the player's own excuse quoted back at him ("unlucky"), and a
workplace-seniority sting that only this put-upon character would file —
at 145 of the allowed 199 characters.

`main.py` also validates the line against the gate (single line, 1–199
characters counted as characters rather than UTF-8 bytes, rating and both
counts present) before writing it, so a careless edit fails loudly instead
of producing an invalid entry.

## Run it

```sh
python3 main.py   # writes the line to /output/entry.txt
```

No dependencies; Python 3 standard library only.

## License

MIT — see [LICENSE](LICENSE).
