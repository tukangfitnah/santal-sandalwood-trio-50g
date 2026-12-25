# SPDX-License-Identifier: 0BSD
"""Write the Santal 33-inspired kitchen perfume formula to /output/entry.txt.

Intent: a 50.0 g batch at 20% concentrate where a sandalwood trio
(Australian sandalwood oil, Sandalore, Javanol) carries the creamy core,
cedars give dry structure, and cypriol plus a leather accord stay low so
the smoky papyrus-leather edge never swamps the wood.
"""

import os

ENTRY = """Santal 33-inspired EDP, own blend: 50.0g at 20% = 10.0g aroma + 40.0g perfumer's ethanol 96%. Cosmetic grade.
TOP: cardamom oil 0.30g, violet leaf abs. 10% in DPG 0.50g.
HEART: orris butter 0.20g, Hedione 1.00g (iris air).
BASE: Aust. sandalwood 2.60g, Sandalore 0.90g, Javanol 0.60g (creamy core), Atlas cedar 0.80g, Virginia cedar 0.50g, ambroxan 0.60g, Iso E Super 1.20g, cypriol 0.30g (papyrus smoke), Suederal leather 0.30g, DPG 0.20g.
Check: 0.8+1.2+8.0=10.0g; base 80%, sandalwood leads, smoke/leather low.
MIX: tare amber bottle; warm DPG+ambroxan 40C clear; add base/heart/top, tare each, swirl 1min; ethanol slowly, shake 30s. Macerate dark 4wk, shake daily wk1, blotter 7/14/28d; chill/filter if hazy, rest 48h.
FIX: sharp cedar -0.20 Atlas +0.20 sandalwood; too smoky halve cypriol+Suederal +0.30 Iso E; flat top +0.10 cardamom -0.10 Iso E.
SAFETY: patch-test inner elbow 24-48h, stop if red/itchy; obey IFRA/supplier limits; flammable, keep from flame/eyes/broken skin, never ingest."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
