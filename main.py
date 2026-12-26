"""
Final-iteration entry for the funniest one-line toaster excuse bounty.

Round-2 autopsy (rank 104/1820, score 603634, about 60%, outside paid 5;
one-liner paid cutoff is roughly 69-70%):
    "I blackened your toast because you haven't emptied my crumb tray since
    your ex moved out; it joined three generations of bagels at their
    cremation."
    The crumb tray, departed ex, and cremation image are concrete, but the
    line reads as one long literary explanation. "Three generations of
    bagels" feels forced, the single punch is "cremation", and there is no
    second turn exposing the owner's present-day embarrassing habit. Its
    voice is more writerly than petty, which is exactly what a pairwise
    judge punishes once the first image has landed.

Tournament of new angles (each judged pairwise against the round-2 line and
against the other candidates on: concrete detail/image first, convincing
petty first-person toaster voice, a specific trivial grudge, a second turn
that exposes the owner's status/habit/shame, and a personal punch in the
final word):

    1. Dial blamed in front of a date who will not stay for breakfast.
       Concrete dial-to-7 grudge and a real second turn, but the closing
       word "breakfast" is a soft landing, so it loses to the winner.
    2. Lever forced the way the owner forces texts back from an ex.
       Good toaster mechanics, but "force every text back" is muddled and
       the ex angle repeats the round-2 line's territory.
    3. Third re-toast eaten as charcoal rather than admitting payday
       poverty, ending "landlord". Petty and specific, but the landlord
       tag is bolted on and the poverty reveal arrives too early.
    4. Smoke made on purpose so the alarm shames the owner before the
       neighbour he pretends not to watch. Strong scene, but long, and
       "watch" is a weaker final punch than a direct personal hit.
    5. Buttering from the tub with the back-scratching knife, ending
       "animal". Vivid hygiene detail, yet it is one gross image with no
       genuine second turn about the owner's life.
    6. Frozen middle, burnt outside, 7:58 bread, boss blamed on the train.
       Specific and relatable, but the train excuse is familiar and the
       final word carries no personal sting.
    7. Dial set to 2 for her croissant and 6 for his bread, ending
       "emotionally unavailable". The closest rival: concrete settings and
       a labelled second turn. It loses because a croissant in a toaster
       invites a logic nitpick and the label is therapy-speak, less petty
       and less visual than the winner's sink scene.
    8. Crumbs wiped only for mother's visits, toaster introduced as the
       appliance that came with the flat. Charming grievance, but gentle;
       pairwise it reads fond where the winner reads contemptuous.
    9. Defrost never pressed, frozen slices jammed in, sorry whispered in
       the ex's name, ending "Kevin". Funny name punch, but whispering to
       the toaster is forced and it recycles the ex device.
   10. Owner's slice blackened, dog Biscuit's spared, because Biscuit does
       not check his phone for someone better. Warm and specific, but the
       dog's toast needs explaining and "better" lands softer than "you".
   11. Wedding-gift toaster, nine years of 6 a.m. hangovers, black toast as
       the only anniversary card deserved. A complete story, yet the
       hangover detail is generic and the ending is sentimental.

Winner analysis, criterion by criterion:
    - Concrete detail/image first: eating standing over the sink in
      yesterday's shirt is an instantly pictured, specific habit, not an
      abstraction.
    - Convincing toaster voice: "so I assumed we'd both given up" is the
      petty, deadpan reasoning of an appliance that has watched this every
      morning and quietly joined in.
    - Specific trivial grudge: the excuse is not a grand betrayal but
      contempt for how the owner eats, which suits a toaster's scale.
    - Second turn: "plates, dignity, and you" escalates from tableware to
      self-respect to the owner himself, exposing his current state rather
      than only retelling an old grievance.
    - Personal punch last: the final word is "you", the most direct hit
      available, where the round-2 line ends on the literary "cremation".
    Against the round-2 line it is shorter, more visual, pettier, and has
    the missing second turn, so it is clearly better rather than a
    sideways rewrite.
"""

from pathlib import Path

ENTRY = (
    "I charred it because you eat standing over the sink in yesterday's "
    "shirt, so I assumed we'd both given up on plates, dignity, and you."
)

OUTPUT_PATH = Path("/output/entry.txt")


def check_entry(entry: str) -> None:
    """Enforce the bounty gates before anything is written."""
    assert entry, "entry must not be empty"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert len(entry) <= 160, f"entry is {len(entry)} characters, over 160"
    assert not (
        len(entry) >= 2 and entry[0] == entry[-1] and entry[0] in "\"'"
    ), "entry must not be wrapped in surrounding quotes"
    assert entry == entry.strip(), "entry must not have surrounding space"
    assert "  " not in entry, "entry must not contain double spaces"


def main() -> None:
    check_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
