# Mahogany Teakwood-inspired candle: an original kitchen recipe.
#
# Design notes for this entry (written for this bounty):
# - The blend is built only from the four public notes named in the
#   task: rich mahogany, black teakwood, dark oak and frosted
#   lavender. Nothing else is added, so the scent stays on-brief.
# - Mahogany leads because it is the note people remember first;
#   teakwood sits just behind it to keep the woods dark and dry.
# - Dark oak is kept smaller: too much turns the candle smoky and
#   buries the lavender, which should read as a cool top note.
# - Frosted lavender is the smallest share on purpose. In a candle
#   it lifts the woods; at a higher share it turns soapy.
# - The batch fills one 240 ml jar: 180 g wax plus 16 g fragrance
#   oil is 196 g total, a fragrance load of about 8.9% of the wax
#   weight, inside the usual 6-10% range for soy-coconut wax.
# - Every amount is a whole gram so a kitchen scale can weigh it
#   without drops, spoons or guesswork.
# - Temperatures are given in Celsius with the reason for each
#   step, because overheating fragrance oil is the most common
#   beginner mistake and it flattens exactly the top note here.
# - Cure time is stated plainly: soy blends keep improving for a
#   week or more, and burning early gives a weak first impression.
# - The safety note is one sentence a maker can actually follow:
#   trim, time limit, supervision and a heatproof surface.
#
# The program below writes the recipe to the output directory and
# checks its own length and note coverage before finishing, so a
# broken edit fails loudly here instead of at the gate.

import os

# The recipe text itself. Keep it under the 1000-character gate
# limit, with room to spare, and keep every public note named.
RECIPE = """Mahogany Teakwood-inspired candle (original blend, not the proprietary formula)

Makes one 240 ml jar candle, about 7 cm across.
Weigh: 180 g soy-coconut wax; fragrance oil 16 g total (8.9% of wax): rich mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g. Wick: 1 ECO-8 cotton wick, stuck to the jar base and held centred.

1. Melt the wax in a jug in a pan of simmering water to 75C; never over direct heat.
2. Take it off the heat and let it cool to 60C.
3. Stir in the fragrance oil slowly for 2 minutes, woods first and lavender last, so it binds instead of pooling.
4. At about 55C, pour slowly down the side of the jar to avoid air pockets; leave a little wax to top up any sinkhole.
5. Cool undisturbed at room temperature, then lid it and cure 10 days before first burn so the woods and lavender settle.

Burn safely: trim the wick to 5 mm before every burn, burn at most 4 hours at a time on a heatproof surface, and never leave it unattended."""

# Words that must appear, one per public note, plus the practical
# pieces the brief asks for: wax, load, wick, cure and safety.
REQUIRED = [
    "mahogany",
    "teakwood",
    "dark oak",
    "frosted lavender",
    "180 g",
    "16 g",
    "ECO-8",
    "cure 10 days",
    "Burn safely",
]

# Gate limit from the rules: 1 to 1000 characters of UTF-8 text.
LIMIT = 1000


def check(text):
    # Length first: an over-long entry is invalid whatever it says.
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, limit {LIMIT}")
    # Then note coverage, case-insensitively, so an edit that drops
    # a public note is caught before submission.
    lowered = text.lower()
    missing = [word for word in REQUIRED if word.lower() not in lowered]
    if missing:
        raise SystemExit(f"missing required pieces: {missing}")
    # The fragrance split must add up to the stated 16 g load:
    # 6 + 5 + 3 + 2. If someone retunes the blend, this arithmetic
    # comment is the reminder to keep the total honest.
    assert 6 + 5 + 3 + 2 == 16
    # Load check: 16 g in 180 g wax rounds to the stated 8.9%, and
    # the 196 g total is what fills the 240 ml jar once set.
    assert round(16 / 180 * 100, 1) == 8.9
    assert 180 + 16 == 196
    return len(text)


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the fallback
    # named in the rules when the variable is unset.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    count = check(RECIPE)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")
    print(f"wrote {path} ({count} chars, limit {LIMIT})")


if __name__ == "__main__":
    main()
