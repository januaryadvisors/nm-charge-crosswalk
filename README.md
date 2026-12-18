# New Mexico charge crosswalk

A searchable lookup of every charge description in the New Mexico AOC state court
criminal charge data (cases filed 2017 or later) and the category it's counted under.
Prepared by January Advisors.

**Live site:** https://januaryadvisors.github.io/nm-charge-crosswalk/

## Files

| File | What it is |
|---|---|
| `crosswalk.csv` | One row per charge description: exactly as it appears in the court data, with its category, domestic-violence flag, charge count, share of all charges |
| `crosswalk_by_category.csv` | One row per category: charge count, share, number of descriptions, cumulative share |
| `prepare_data.py` | Builds the two CSVs from the pew-new-mexico exports, keeping only the lookup columns |
| `index.html` | The lookup page. Self-contained; it loads `crosswalk.csv` from the same folder |

## Updating

The CSVs are generated in the (private) `pew-new-mexico` project, not here. To refresh:

1. In `pew-new-mexico`, re-run `rscripts/export_charge_crosswalk.R`.
2. From this folder, run `python3 prepare_data.py ../pew-new-mexico/output`. It writes
   `crosswalk.csv` and `crosswalk_by_category.csv` with only the lookup columns
   (charges, categories, counts). Don't copy the exports in directly: they carry
   internal columns, such as `assigned_by`, that aren't meant for the public files.
3. Update the dates in the footer of `index.html` ("Source" paragraph).
4. Commit and push. GitHub Pages redeploys within a minute or two.

The page reads the CSV columns by name, so keep the column names unchanged.
