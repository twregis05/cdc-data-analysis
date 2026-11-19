"""Split the raw BRFSS file into two column halves, one per person.

part1.csv: row_id + _STATE .. CRGVLNG2                  (Trenton, Python)
part2.csv: row_id, _STATE, SEQNO + LASTSMK2 .. end      (wife, R)

row_id (1..N, position in the source file) is the join key. Don't re-sort or
drop rows before joining. SEQNO alone is NOT unique (it restarts in each
state), but (_STATE, SEQNO) is, so both stay in both files as a check.
Don't drop rows while cleaning; add a flag column instead.
Outputs are git-ignored (too large). Each person runs this locally.

Usage: python cleaning/split_columns.py [--src PATH] [--out-dir DIR]
"""
import argparse
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
KEY = ["_STATE", "SEQNO"]
ID = "row_id"
LAST_COL_PART1 = "CRGVLNG2"


def find_source() -> Path:
    # TODO: once the file is moved to data/raw/, the first candidate is used.
    for p in (ROOT / "data" / "raw" / "LLCP2025.xpt", ROOT / "data" / "LLCP2025.xpt"):
        if p.exists():
            return p
    raise FileNotFoundError("LLCP2025.xpt not found in data/raw/ or data/")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", type=Path, default=None)
    ap.add_argument("--out-dir", type=Path, default=ROOT / "data" / "clean")
    args = ap.parse_args()

    src = args.src or find_source()
    df = pd.read_sas(src, format="xport", encoding="infer")

    if df[KEY].isna().any().any() or df.duplicated(KEY).any():
        raise ValueError(f"{KEY} is not a unique, non-missing key")

    df.insert(0, ID, range(1, len(df) + 1))
    cols = list(df.columns)
    split = cols.index(LAST_COL_PART1) + 1
    part1 = df[cols[:split]]  # already has row_id (first column)
    part2 = df[[ID] + KEY + [c for c in cols[split:] if c not in KEY]]

    args.out_dir.mkdir(parents=True, exist_ok=True)
    part1.to_csv(args.out_dir / "part1.csv", index=False)
    part2.to_csv(args.out_dir / "part2.csv", index=False)
    print(f"part1: {part1.shape}  part2: {part2.shape}  (both include {ID})")


if __name__ == "__main__":
    print('Cleaning started...')
    main()
    print('Done!')
