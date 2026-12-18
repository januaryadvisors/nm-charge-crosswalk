# New Mexico charge crosswalk

A searchable lookup of every charge description in the New Mexico AOC state court
criminal charge data (cases filed 2017 or later) and the category it's counted under.
Prepared by January Advisors.

**Live site:** https://januaryadvisors.github.io/nm-charge-crosswalk/

## Files

| File | What it is |
|---|---|
| `crosswalk.csv` | One row per charge description: category, domestic-violence flag, normalized description, charge count, share of all charges, and how the category was assigned |
| `crosswalk_by_category.csv` | One row per category: charge count, share, number of descriptions, cumulative share |
| `index.html` | The lookup page. Self-contained; it loads `crosswalk.csv` from the same folder |

## Updating

The CSVs are generated in the (private) `pew-new-mexico` project, not here. To refresh:

1. In `pew-new-mexico`, re-run `rscripts/export_charge_crosswalk.R`.
2. Copy `output/charge_crosswalk_by_description.csv` here as `crosswalk.csv`, and
   `output/charge_crosswalk_by_category.csv` as `crosswalk_by_category.csv`.
3. Update the dates in the footer of `index.html` ("Source" paragraph).
4. Commit and push. GitHub Pages redeploys within a minute or two.

The page reads the CSV columns by name, so keep the column names unchanged.
