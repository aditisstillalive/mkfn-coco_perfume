"""Home perfume recipe writer for the make.fun bounty
"The Coco Mademoiselle Copycat Perfume Recipe Contest".

The formula lives below as data: each ingredient's tier, the public note it
carries and its drop count. The program checks that every public note is
covered in its tier, works out the dilution for the bottle, renders one
short recipe with ordered steps and writes it to /output/entry.txt
(gate: 1-800 chars, not blank).
"""
import os
import sys

CAP = 800
OUT_DIR = sys.argv[1] if len(sys.argv) > 1 else "/output"

# Public notes of the fragrance, by tier, as the brief gives them.
PUBLIC_NOTES = {
    "top": ["orange", "bergamot"],
    "heart": ["rose", "jasmine", "lychee"],
    "base": ["patchouli", "vetiver", "vanilla", "musk"],
}

DROP_ML = 0.05          # one drop from a standard 18 mm dropper
BOTTLE_ML = 10
ALCOHOL_ML = 8

# (tier, ingredient as sold, note it carries, drops)
FORMULA = [
    ("base", "patchouli", "patchouli", 6),
    ("base", "vetiver", "vetiver", 2),
    ("base", "vanilla absolute", "vanilla", 3),
    ("base", "white musk fragrance oil", "musk", 5),
    ("heart", "rose absolute 10% in jojoba", "rose", 5),
    ("heart", "jasmine sambac absolute 10% in jojoba", "jasmine", 3),
    ("heart", "lychee fragrance oil", "lychee", 3),
    ("top", "bergamot FCF (bergapten-free)", "bergamot", 7),
    ("top", "sweet orange", "orange", 6),
]

# Eight angles for the blend's own idea; one is used.
ANGLES = [
    "Orange and patchouli get equal drops: a bright lid on a dark floor, the tension at the scent's core.",
    "Lychee goes in with the rose so the heart reads juicy, not powdery.",
    "Build it bottom-up, base first, so you can smell it change at each step.",
    "A noon version: more bergamot than orange, for a drier, crisper open.",
    "Vetiver kept to two drops, just enough to dry the vanilla down.",
    "Musk as the cushion: five drops so the rose sits soft on skin.",
    "Smell a paper strip after each tier and stop early if you love it.",
    "Twenty percent oils, eau de parfum strength, so it lasts an afternoon out.",
]
ANGLE = 0


def drops(tier):
    return [(name, n) for t, name, _, n in FORMULA if t == tier]


def render():
    total = sum(n for *_, n in FORMULA)
    pct = round(100 * total * DROP_ML / BOTTLE_ML)
    line = lambda tier: ", ".join(f"{name} {n}" for name, n in drops(tier))
    return "\n".join([
        "Noon Mademoiselle: a 10 ml spray inspired by Coco Mademoiselle's public notes, not a copy.",
        f"You need: 10 ml glass spray bottle, {ALCOHOL_ML} ml perfumer's alcohol or 95% grain alcohol "
        "(about 1 1/2 tsp), skin-safe oils. Count drops straight into the bottle:",
        f"1. Base: {line('base')}.",
        f"2. Heart: {line('heart')}.",
        f"3. Top: {line('top')}.",
        "4. Add the alcohol, cap, shake 30 seconds.",
        "5. Rest overnight in a dark cupboard, shake, spray.",
        f"{total} drops in {BOTTLE_ML} ml is about {pct}%, eau de parfum strength. "
        "Patch-test on your inner arm; keep off eyes.",
        "The idea: " + ANGLES[ANGLE],
    ])


def problems(text):
    found = []
    for tier, notes in PUBLIC_NOTES.items():
        carried = {note for t, _, note, _ in FORMULA if t == tier}
        for note in notes:
            if note not in carried:
                found.append(f"{note} missing from {tier}")
    oil_ml = sum(n for *_, n in FORMULA) * DROP_ML
    if oil_ml + ALCOHOL_ML > BOTTLE_ML:
        found.append(f"{oil_ml + ALCOHOL_ML:.1f} ml overflows the bottle")
    if not text.strip():
        found.append("blank")
    if len(text) > CAP:
        found.append(f"{len(text)} chars > {CAP}")
    return found


def main():
    text = render()
    issues = problems(text)
    print(f"{len(text)} chars; {'ok' if not issues else '; '.join(issues)}", file=sys.stderr)
    assert not issues, issues
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
