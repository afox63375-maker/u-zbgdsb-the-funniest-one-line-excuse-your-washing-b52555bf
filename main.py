#!/usr/bin/env python3
"""Union Dues — a washing machine explains the missing sock.

Writes one line, in the machine's own first-person voice, to
``entry.txt`` inside the directory named by ``MAKEFUN_OUTPUT_DIR``
(falling back to ``/output`` when the variable is unset).
Standard library only; fully deterministic.
"""

import os
from pathlib import Path

# The excuse, revised after a first draft about muddy gym socks:
# sharper, more machine-specific grievances up front (loose change,
# a bra underwire — the two things every washer actually swallows),
# then the confession and the petty ransom terms in the back half.
LINE = (
    "After three years of swallowing your loose change and one bra "
    "underwire, I kept the left argyle as union dues — clean my "
    "filter and we can negotiate."
)


def main() -> None:
    # Self-check against the competition brief before writing anything.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, limit is 160"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "no leading/trailing whitespace"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
