# Test Fixture Answer Key

## Baseline Dataset

**File:** `data/sample_customers.csv`

- Records: 120
- Columns: 6
- Selected target: `churned`
- Expected missing target labels: 0

Keep this baseline unchanged.

## Missing Target Labels Fixture

**File:** `data/sample_customers_missing_labels.csv`

This file copies the baseline with exactly three `churned` values removed.

| Customer ID | Expected record row including header |
|---|---:|
| 1005 | 6 |
| 1040 | 41 |
| 1100 | 101 |

### Expected Results

- Records: 120
- Columns: 6
- Selected target: `churned`
- Missing target labels: 3
- Reported record rows: 6, 41, 101

Record rows count the header as row 1. These fixtures contain one record per line and no blank lines.

## Planned Browser Checks

1. Upload the baseline and select `churned`: expect zero missing labels.
2. Upload the missing-label fixture and select `churned`: expect three missing labels at rows 6, 41, and 101.
3. Reload the baseline and select `churned`: expect zero missing labels with no previous warning.

**Execution status:** All three planned browser checks passed on
November 30, 2026. See docs/test_results.md for observed results
and the tested commit.