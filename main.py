#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text to the make.fun output file.

Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
not only whitespace. The recipe below represents every publicly known
note named in the brief (black coffee, vanilla, jasmine, orange
blossom, pear, pink pepper, patchouli, cedar) with grams that sum
exactly to the stated batch total.
"""

import os
from pathlib import Path

# Selected from three full candidates (balanced / floral-forward /
# coffee-forward) scored on note accuracy, sensible grams, safety and
# clarity: the balanced version keeps coffee-vanilla dominant with the
# white flowers, pear/pink-pepper top and patchouli/cedar base audible.
RECIPE = """Coffee-Vanilla White-Flower Perfume (inspired-by Black Opium)
Yield 10.00g (~10ml) spray, 20% oils.
Oils (2.00g): black coffee CO2 0.30g, vanilla oleoresin 0.50g, jasmine absolute 0.25g, orange blossom absolute 0.20g, pear accord 0.25g, pink pepper 0.10g, patchouli 0.25g, cedarwood 0.15g. Perfumer's alcohol 8.00g. Batch 2.00+8.00=10.00g.
1. Weigh oils in 15ml glass vial at 20-24C. Check: dark amber; sniff coffee, then vanilla.
2. Add alcohol in 2 parts, swirl 30s each. Check: clear, no beads; sniff pear/pink-pepper sparkle.
3. Cap, shake 10s, macerate dark/cool 14 days. Check days 1,3,7,14: sniff strip 0,1,4h; look for haze.
4. If hazy, chill 4C 24h, paper-filter. Check: bright/clear. Bottle 10ml spray; label/date.
Fixes (1 drop): too sweet->cedar; too sharp->vanilla; fades->patchouli; flat flowers->jasmine.
Safety: patch test inner elbow 24h; stop if red/itchy. External only; avoid eyes, broken skin, flame. Keep from children. Store dark 15-22C; use 12mo."""


def main() -> None:
    text = RECIPE + "\n"
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")

    read_back = entry_path.read_text(encoding="utf-8")
    assert read_back == text, "read-back verification failed"
    assert 1 <= len(read_back) <= 1000
    print(f"wrote {entry_path}: {len(read_back)} chars")


if __name__ == "__main__":
    main()
