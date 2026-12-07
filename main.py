"""Write the fixed Christmas Day 2026 BTC forecast as UTF-8 without a newline."""

import os
from pathlib import Path


ENTRY = (
    "BTC is near $47,000 on 7 Dec after the 4-5 Dec crash to about $41,000; "
    "the 6 Dec close near $47,200 shows a recovery, not a repaired trend. "
    "Losses of 38% in 30 days and 47% YTD leave selling pressure unresolved. "
    "Reuters on 7 Dec linked the selloff to fears AI could break encryption; "
    "that narrative can revive without proof. Year-end liquidity may amplify "
    "moves; thinner trading is an assumption, not a measured fact here. "
    "My forecast range is $42,000-$54,000 with 55% confidence of finishing "
    "inside it. I assume encryption fears ease and crash lows hold; "
    "a confirmed encryption break or a renewed breach of those lows would "
    "invalidate the recovery case. Christmas Day 2026 BTC call: $48,000"
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
