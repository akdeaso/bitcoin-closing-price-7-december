"""make.fun entry: Bitcoin Closing Price on 7 December.

Writes one price call (one exact price, one sentence of reasoning) to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when that is unset.

The number is the 38.2% Fibonacci retracement of the Binance BTC/USDT fall
from the 1 December high to the 5 December low:
    40,832.87 + 0.382 * (61,500.00 - 40,832.87) = 48,727.71 -> $48,728
"""

import os
import sys

SWING_HIGH = 61500.00  # Binance BTC/USDT daily high, 1 December
SWING_LOW = 40832.87  # Binance BTC/USDT daily low, 5 December
DOUBLE_TOP = 47383  # 7 December intraday high, just above the 6 December high of 47,314

PRICE = round(SWING_LOW + 0.382 * (SWING_HIGH - SWING_LOW))

ENTRY = (
    f"${PRICE:,} — Short covering through the ${DOUBLE_TOP:,} double top carries "
    f"the close to the 38.2% Fibonacci retracement of the crash from "
    f"${SWING_HIGH:,.0f} to ${SWING_LOW:,.0f}."
)

MAX_CHARS = 240


def check(text: str) -> str:
    """Return the text if it is a valid entry, otherwise raise ValueError."""
    if not text.strip():
        raise ValueError("entry text is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} characters, limit is {MAX_CHARS}")
    return text


def main() -> int:
    try:
        text = check(ENTRY)
    except ValueError as err:
        print(f"refusing to write: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
