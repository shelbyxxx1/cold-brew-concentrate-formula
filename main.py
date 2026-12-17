"""Cold-brew concentrate formula entry.

Writes one repeatable 1:8 concentrate formula to entry.txt in the
output directory chosen by the grader (MAKEFUN_OUTPUT_DIR, else /output).
"""

import os
from pathlib import Path

# Exact ratios first: 100 g coffee to 800 g water is the 1:8 concentrate,
# diluted 1:1 at serving. The quantified salt pinch and the no-squeeze
# strain are the bitterness controls.
FORMULA = (
    "Stir 100g breadcrumb-coarse coffee + 0.5g salt into 800g cold water "
    "(1:8) in jar; cover, steep 16h in fridge. Strain, never squeeze. "
    "Dilute 1:1 over ice; salt cuts bitterness."
)


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def checked_formula() -> str:
    # The gate is 1-180 UTF-8 characters; keep the shipped line inside it.
    if not 1 <= len(FORMULA) <= 180:
        raise ValueError("formula outside the 1-180 character gate")
    return FORMULA


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(checked_formula(), encoding="utf-8")


if __name__ == "__main__":
    main()
