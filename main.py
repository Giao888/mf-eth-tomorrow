"""ETH price call for tomorrow (Dec 10, 2026, UTC).

Entry for make.fun's "ETH Tomorrow: Sharpest Price Call Wins" bounty.
Writes the call to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Anchored to the live market at build time (Dec 9, 2026, ~09:50 CST):
ETH ~$1,433, down ~14% over 7 days and ~32% over 30 days. It bounced
~15% from the weekend low of $1,247, touched $1,500 on Monday, then
slipped back; Dec 8 range $1,407-$1,467.20. The Federal Reserve
announces its interest rate decision today (Dec 9), the checkable
catalyst. One direction (short), one catalyst (the Fed decision),
one exact invalidation level: a daily close above $1,467.20, the
Dec 8 high, proves the call wrong.
"""

import os
import re
import sys

# The call: short ETH into tomorrow, Fed decision as catalyst,
# invalidation at the Dec 8 high of $1,467.20. One sentence, 167 chars.
# The level is exact and checkable: a daily close above it kills the
# call, a close below it leaves the short alive.
CALL = (
    "Short ETH into tomorrow: the Fed decision lands today and the "
    "$1,500 rejection leaves no bid underneath -- invalidated on a "
    "daily close above $1,467.20, yesterday's high."
)

MAX_CHARS = 240


def entry_text() -> str:
    """Return the one-sentence call, validated against the gate."""
    text = CALL.strip()
    if not text:
        raise ValueError("call must not be empty")
    if not text.strip():
        raise ValueError("call must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"call is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("call must be a single line")
    # Sentence-ending periods only: a decimal point inside $1,467.20
    # is followed by a digit, never by whitespace or end-of-string.
    if len(re.findall(r"\.(?=\s|$)", text)) != 1 or not text.endswith("."):
        raise ValueError("call must be exactly one sentence")
    text.encode("utf-8")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry_text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
