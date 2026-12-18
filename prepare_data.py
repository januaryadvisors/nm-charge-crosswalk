"""Build the public CSVs from the pew-new-mexico crosswalk exports.

Keeps only the lookup columns (charge -> category, with counts); internal
columns such as assigned_by are dropped. Fails if an expected column is missing.

Usage (from this folder):
    python3 prepare_data.py ../pew-new-mexico/output
"""
import csv
import sys
from pathlib import Path

KEEP = {
    "charge_crosswalk_by_description.csv": (
        "crosswalk.csv",
        ["charge_description", "charge_category", "domestic_violence_flag",
         "normalized_description", "n_charges", "pct_of_charges"],
    ),
    "charge_crosswalk_by_category.csv": (
        "crosswalk_by_category.csv",
        ["charge_category", "n_charges", "pct_of_charges", "n_descriptions",
         "cumulative_pct"],
    ),
}

src_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "../pew-new-mexico/output")
out_dir = Path(__file__).resolve().parent

for src_name, (out_name, cols) in KEEP.items():
    with open(src_dir / src_name, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in cols if c not in reader.fieldnames]
        if missing:
            sys.exit(f"{src_name}: missing columns {missing}")
        rows = [{c: r[c] for c in cols} for r in reader]
    with open(out_dir / out_name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{out_name}: {len(rows):,} rows, columns: {', '.join(cols)}")
