# Test Results

## Missing Target Labels

**Test date:** November 30, 2026  
**Tested commit:** b52b322  
**Method:** Manual testing in the local Streamlit browser interface  
**Tester:** Darien Ho  
**Selected target:** `churned`

| Test | Input or action | Expected result | Observed result | Status |
|---|---|---|---|---|
| ML01 | Upload `sample_customers.csv` | 120 rows, 6 columns, zero missing target labels | 120 rows, 6 columns, zero missing target labels | Pass |
| ML02 | Upload `sample_customers_missing_labels.csv` | 120 rows, 6 columns, three missing target labels at rows 6, 41, and 101 | 120 rows, 6 columns, three missing target labels at rows 6, 41, and 101 | Pass |
| ML03 | Replace the fixture with the baseline without restarting the application | Zero missing target labels; previous warning disappears | Zero missing target labels; previous warning disappeared | Pass |

## Outcome

All three checks behaved as expected. No defects were reported during this test sequence.

These results demonstrate the tested missing-label behavior and successful refresh when switching files. They do not establish review-time savings or performance across other datasets.

Additional validation and failure cases remain pending.