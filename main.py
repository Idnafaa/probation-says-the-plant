#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Probation, Says the Plant — a houseplant files its annual review.

The appraisal is assembled from its formal sections so the corporate
frame stays visible in the code: a verdict, the evidence (fourth
plant in the pot, radiator placement, one spite-grown leaf, a muted
watering app), and the closing note about the previous three.
"""

import os

CHAR_LIMIT = 200

REVIEW = {
    "verdict": "Recommendation: probation.",
    "tenure": "I'm the fourth plant in this pot by the radiator",
    "output": "I grew one leaf this year out of spite",
    "support": "you muted the watering app",
    "predecessors": "the previous three are in the compost",
}


def assemble(review):
    """Join the appraisal sections into the single filed line."""
    evidence = ", ".join(
        (review["tenure"], review["output"], f"and {review['support']}")
    )
    return f"{review['verdict']} {evidence} \u2014 {review['predecessors']}."


def check_filing(line):
    """Refuse to file anything but one line inside the gate."""
    anchors = ("probation", "radiator", "watering app", "compost")
    missing = [word for word in anchors if word not in line]
    if missing:
        raise ValueError(f"review lost its evidence: {missing}")
    if "\n" in line or not 1 <= len(line) <= CHAR_LIMIT:
        raise ValueError(f"review breaks the gate at {len(line)} chars")
    return line


def output_folder():
    """Prefer the harness folder, then the generic one, then /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main():
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    line = check_filing(assemble(REVIEW))
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"filed entry.txt ({len(line)}/{CHAR_LIMIT} chars)")


if __name__ == "__main__":
    main()
