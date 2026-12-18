"""make.fun entry: "The 3-Minute Barista: Cold Brew".

The recipe is built so a first-time brewer can repeat it exactly
from one line. The hands-on promise comes first ("3 min hands-on"),
then the steep ratio is pinned in grams -- 100g coarse (breadcrumb)
coffee to 500g cold water, a 1:5 concentrate -- with the grind size
given as a kitchen comparison instead of a dial number. Stir 10s,
steep 12h in the fridge, paper-strain for a clean cup. The serving
ratio is where cold-brew recipes usually go ambiguous, so the
dilution names its direction: "Dilute 1:2 with water" means one
part concentrate to two parts water, never the reverse. It closes
with a dosed flavor secret -- 0.3g salt erases bitterness -- small
enough not to taste salty, precise enough to repeat.
"""

import os

# Gate: a single line of 1-180 characters; this entry is 171, verified
# by re-running main.py after the editor revision (entry text unchanged).
ENTRY = (
    "3 min hands-on: 100g coarse (breadcrumb) coffee + 500g cold water, "
    "stir 10s, steep 12h in fridge. Paper-strain. Dilute 1:2 with water. "
    "Secret: 0.3g salt erases bitterness."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 180, f"entry must be 1-180 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
