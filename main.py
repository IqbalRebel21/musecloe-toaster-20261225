"""The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast.

Writes exactly one line of English (<=160 characters) to /output/entry.txt,
in the toaster's own first-person voice.

Line design, against the published judge brief (most important first):
1. On subject: a first-person excuse from the toaster for the burnt toast.
2. Concrete detail: three years of stuck bagels fished out with a metal
   fork -- a specific owner habit every reader can picture, with a specific
   duration, not the crumb-tray example the brief itself names (hundreds of
   entries will use that one; this grudge is this toaster's own).
3. Convincing voice: petty and put-upon -- "for three years" is the sound
   of an appliance that has been keeping count, and "finally" is the
   release of a grudge, not an accident.
4. Punchline in the back half, funniest word last: "electricity" -- the
   fork-in-the-slots danger every reader knows, finally returned, which
   also explains the charcoal: today's toast took the full charge instead
   of the owner. The setup honestly supports both readings (a fork in a
   live toaster was always about electricity), so the twist lands as
   inevitable, and it stays funny on re-read.
5. No generic filler: no "accident", no apology, every word serves the
   setup or the punch. 21 words, well under the 160-character gate.
"""

import os

LINE = (
    "For three years you've fished stuck bagels out of me with a metal "
    "fork, so today I finally returned the electricity."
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
