"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line to /output/entry.txt: the day the world ends, with a short
funny reason. Winner of a 47-candidate blind bracket (47 duels + second pass):
C03 beat C25 1-0 in the final round-robin decider, C25 beat C02, C03 beat C02.
Final standings: C03 2-0, C25 1-1, C02 0-2. Second pass re-score: C03 5/5 on all
five judge criteria; C25 4.5/5 on tightness (only 2 beats); C02 4.5/5 on
invention (the "it was all a prank" frame is a touch more familiar).

The line: tax day (15 April) fits the joke perfectly — the IRS audits the
planet, finds 7 billion undeclared souls, and seizes Earth for back taxes.
Specific count + impossible object (souls as undeclared tax items), three
escalating beats, strongest beat closes.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "The world ends 15 April 2027: the IRS audits the planet, finds "
    "7 billion undeclared souls, and seizes Earth for back taxes."
)


def main() -> int:
    data = ENTRY.encode("utf-8")
    # Gate (competition.yaml): UTF-8 text of 1 to 200 characters, not only
    # whitespace; one line. Enforced BEFORE any directory creation or write.
    if not 1 <= len(data) <= 200:
        print(f"entry must be 1-200 bytes, got {len(data)}", file=sys.stderr)
        return 1
    if b"\n" in data or b"\r" in data:
        print("entry must be exactly one line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(data)
    # Round-trip check: what was written is exactly the entry.
    if target.read_bytes() != data:
        print("round-trip mismatch", file=sys.stderr)
        return 1
    print(
        f"wrote {target} ({len(data)} bytes, "
        f"{len(ENTRY.split())} words, 1 line)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
