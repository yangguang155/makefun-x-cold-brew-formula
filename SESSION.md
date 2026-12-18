# Session note — The 3-Minute Barista: Cold Brew

- Contest: "The 3-Minute Barista: Cold Brew"
- Slug: `u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f`
- Repo (planned, not created): `yangguang155/makefun-x-cold-brew-formula`
- Gate: program writes `/output/entry.txt`, UTF-8, single line, 1–180 characters.

## Process

Judge criteria, in order: (1) a complete recipe; (2) ratio precision; (3) repeatability; (4) flavor / secret; (5) clear steps.

Eight drafts were blind-judged pairwise against 3 decoys by the criteria above: draft C1 won 10-0, beating all 3 decoys. A mutation round then rewrote the winner several ways and blind-judged the variants against the original and the decoys: C1 still won 8-0, again 3-0 against the decoys, so the original text was kept verbatim as the final entry.

Winning text (verbatim, 171 characters):

> 3 min hands-on: 100g coarse (breadcrumb) coffee + 500g cold water, stir 10s, steep 12h in fridge. Paper-strain. Dilute 1:2 with water. Secret: 0.3g salt erases bitterness.

## Why it won

C1 is the only draft that spells out the direction of the dilution — "Dilute 1:2 with water" — so the concentrate-to-water ratio cannot be read backwards, which is exactly what ratio precision and repeatability reward. Everything else a second brew needs is also pinned to a number: 100g coarse (breadcrumb) coffee, 500g cold water, stir 10s, steep 12h in the fridge, paper-strain, and a dosed flavor secret (0.3g salt erases bitterness) instead of a vague tip. The steps run in brew order and fit in one clear line.

## Build / verification

Built locally in `~/workspace/makefun/entries/x-cold-brew-formula/` with four files: `main.py` (stdlib only, ENTRY constant verbatim, docstring explaining the recipe logic, asserts single line and 1–180 characters (the gate), writes `$MAKEFUN_OUTPUT_DIR/entry.txt` defaulting to `/output`, UTF-8, no trailing newline, and prints the entry), `README.md` (make.fun badges for this slug and repo `yangguang155/makefun-x-cold-brew-formula`, final text, judge criteria, quality-gate record, run instructions), `LICENSE` (MIT, copied from `x-cat-out-of-office`), and this `SESSION.md`.

Verified by running `main.py` with `MAKEFUN_OUTPUT_DIR` pointed at a temp directory: output `entry.txt` is byte-identical to the winning text, 171 characters / 171 UTF-8 bytes, single line, no trailing newline.

## Status

Local entry directory only. No GitHub repository created and nothing submitted to make.fun; those are separate steps.
