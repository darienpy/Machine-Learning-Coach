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

## Missing Feature Values Fixture

**File:** `data/sample_customers_missing_features.csv`  
**Selected target:** `churned`

This fixture copies the baseline with three feature values removed. Target labels remain unchanged.

| Customer ID | Record row including header | Field with removed value |
|---|---:|---|
| 1005 | 6 | `monthly_spend` |
| 1040 | 41 | `support_contacts` |
| 1100 | 101 | `plan_type` |

### Expected Results

- Records: 120
- Columns: 6
- Missing target labels: 0
- Feature columns containing missing values: 3
- Missing feature cells: 3
- Records containing missing feature values: 3

| Feature | Missing count | Percentage of all records | Affected record row |
|---|---:|---:|---:|
| `monthly_spend` | 1 | 0.83% | 6 |
| `support_contacts` | 1 | 0.83% | 41 |
| `plan_type` | 1 | 0.83% | 101 |

Percentages use all 120 records as the denominator and are rounded to two decimal places.

The selected target, `churned`, must be excluded from the feature-value summary. Missing feature values should be reported for review without modifying the source data.

**Execution status:** All four browser checks passed after the corrected fixture was committed. Detailed counts, percentages, and record references matched this answer key. See docs/test_results.md for the test date, observed results, and tested commit.

## Exact Duplicate Records Fixture

**File:** `data/sample_customers_duplicate_records.csv`  
**Selected target:** `churned`

This fixture copies the clean baseline and appends exact copies of the complete records for customers 1005 and 1040.

### Expected Results

- Records: 122
- Columns: 6
- Missing target labels: 0
- Missing feature values: 0
- Exact duplicate groups: 2
- Additional copies beyond the first occurrence: 2
- Records participating in duplicate groups: 4

| Customer ID | Original record row | Appended copy record row |
|---|---:|---:|
| 1005 | 6 | 122 |
| 1040 | 41 | 123 |

Record rows count the header as row 1.

### Counting Convention

An exact duplicate matches another record across all uploaded columns.

This fixture has two additional copies. Including the original occurrences, four records participate in the two duplicate groups.

A generated record-position column must not be included when comparing records, because each position is unique.

Duplicate findings require review. The application must not automatically delete records.

**Execution status:** All five browser checks passed on November 30,
2026, using commit 2f94b96. Counts and record references matched this
answer key. See docs/test_results.md for observed results.

## Duplicate IDs Fixture

**File:** `data/sample_customers_duplicate_ids.csv`
**Selected target:** `churned`
**Selected ID column:** `customer_id`

Expected: 122 records, 6 columns, 2 repeated IDs, 2 extra occurrences
beyond the first occurrence of each ID, and 4 records sharing those IDs.
The fixture has zero exact duplicate records.

| Repeated ID | CSV record rows (header is row 1) |
|---|---|
| 1005 | 6 and 122 |
| 1040 | 41 and 123 |

**Execution status:** All four browser checks passed. The repeated-ID counts and CSV record references matched this answer key. See docs/test_results.md for the observed results and tested commit.

## Invalid Numeric Values Fixture

File `data/sample_customers_invalid_numeric.csv` contains 120 records
and 6 columns. Select `churned` as the target. Select `tenure_months`,
`monthly_spend`, and `support_contacts` as the numeric fields.

| Field | Invalid value | Customer ID | CSV record row |
|---|---|---:|---:|
| `tenure_months` | `unknown` | 1005 | 6 |
| `monthly_spend` | `oops` | 1040 | 41 |
| `support_contacts` | `many` | 1100 | 101 |

Expect three invalid numeric values across three columns. CSV record
rows count the header as row 1. When testing with the existing
missing-feature fixture, expect its blank cells to appear only in the
missing-values report.

**Execution status:** All four browser checks passed. The three flagged values and CSV record rows matched this answer key. See docs/test_results.md for observed results and the tested commit.

