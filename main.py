"""Complimentary Late Checkout — one-line entry for make.fun bounty u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698.

The winning line was picked from six candidates (see ../candidates.md):
the mattress talks like a hotel desk — 2,190 nights is six years of
loyalty, so late checkout runs right up against the 9:30 with HR.
Cap is 280 characters, single line; entry.txt is the only output.
"""

import os
from pathlib import Path

ENTRY = (
    '"Checkout was 7:00, but after 2,190 loyal nights you\'ve earned free late checkout until your 9:30 with HR," purred my mattress in Suite 4B, pulling the duvet over my head like a do-not-disturb sign.'
)
MAX_CHARS = 280


def main() -> None:
    """Write the single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, cap {MAX_CHARS}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
