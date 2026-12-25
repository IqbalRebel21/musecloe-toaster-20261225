"""The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast.

Writes exactly one line of English (<=160 characters) to /output/entry.txt,
in the toaster's own first-person voice.

Round-2 revision. Round 1 placed 568/1624 (win rate about 54%) with:

    For three years you've fished stuck bagels out of me with a metal
    fork, so today I finally returned the electricity.

Why that line lost pairwise, against the published judge brief
(most important first):

1. On subject, only by implication. It never says toast, black, burnt,
   or breakfast. A rival that opens by owning the blackened toast wins
   the first criterion where the two lines differ.
2. One concrete detail, thinly spread. Stuck bagels and a metal fork
   picture well, but "for three years" is the generic duration hundreds
   of entries use, and there is no second toaster-specific noun (no
   crumb tray, setting, lever, or slot) to stack the picture.
3. The voice is literary rather than petty. "Finally returned the
   electricity" is clever wording, and the brief warns that clever
   wording earns credit only when the grudge still comes through.
4. The punchline is abstract. Electricity is inferred, not seen; it
   does not explain charcoal or smoke, and it lands as a soft final
   noun instead of an image.
5. No generic filler, which was its one clean strength, and the new
   line keeps that: no accident, no apology, no wasted word.

Candidates tested pairwise against the round-1 line and each other,
judged in the brief's order (on-subject excuse, concrete detail,
petty one-grudge voice, back-half punchline, no generic filler):

- "...stabbing stuck bagels out of me with a butter knife, I saw my
  chance and gave your toast the electric chair." Beat round 1 (the
  punchline finally explains the black), but kept the same fork
  grudge and the same generic duration, with no second detail.
- "You butter the bread before putting it in me, then act innocent,
  so today I skipped breakfast and went straight to arson." The
  sharpest single punch word, but one habit only: a thin grudge, and
  the excuse is implied rather than owned. Lost on detail and voice.
- "You set me to 7, wandered off to shower, then act shocked: I
  didn't burn your toast, I finished the cremation you scheduled."
  Clean cause and effect, but the toaster is innocent and the owner
  merely negligent; the brief rewards a guilty, grudge-bearing
  toaster, so it lost on voice.
- "Ever since the air fryer arrived, you only touch me when it's
  dirty, so I burned your toast to remind you I can still get hot."
  Original jealousy, but the least toaster-specific picture and a
  punchline that is wordplay rather than image. Lost on detail.
- "I blackened it because you called me 'the cheap one' in front of
  your guests, then fed me a frozen waffle and expected five-star
  service." The strongest rival: a wounded-pride scene with a frozen
  waffle. It lost narrowly because its punchline ("service") is
  abstract and its nouns leave the toaster, while the winner stacks
  crumb tray, ex, bagels, toast, and cremation inside one grudge.
- Winner below. It also beat its own Easter variant ("since Easter")
  because "since your ex moved out" is one particular owner's
  history, not a calendar date any entry could claim, and it beat a
  161-character funeral variant at the gate before judging began.

The winning line, criterion by criterion:

1. On subject in the first four words: "I blackened your toast" is a
   first-person excuse that owns the burning outright.
2. Concrete detail stacked in one picture: a crumb tray (the very
   detail the brief names) unemptied since the owner's ex moved out,
   holding three generations of bagels. Every noun is breakfast.
3. One particular grudge, petty and put-upon: this toaster has been
   keeping the remains, and the timeline of the neglect is the
   owner's own breakup. The semicolon is the deadpan pause of an
   appliance that has waited years to say this.
4. Punchline entirely in the back half, funniest word last:
   "cremation" explains the charcoal and the smoke, turns the tray's
   contents into ancestors, and makes today's toast join them.
5. No generic filler: no accident, no apology, no "sorry", and no
   cleverness that leaves the grudge behind. 147 of 160 characters,
   25 words, one line, no surrounding quotation marks.
"""

import os

LINE = (
    "I blackened your toast because you haven't emptied my crumb tray "
    "since your ex moved out; it joined three generations of bagels "
    "at their cremation."
)


def main() -> None:
    # Self-check against the gate before writing: exactly one line of
    # 1..160 characters, no surrounding quotation marks, not blank.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert not (LINE.startswith('"') and LINE.endswith('"'))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
