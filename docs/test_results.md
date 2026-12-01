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

## Missing Feature Values

**Test date:** November 30, 2026  
**Tested commit:** bd79eae  
**Method:** Manual testing in the local Streamlit browser interface  
**Tester:** Darien Ho  
**Selected target:** `churned`

| Test | Input or action | Observed target result | Observed feature result | Status |
|---|---|---|---|---|
| MF01 | Upload clean baseline | Zero missing labels | No missing feature values | Pass |
| MF02 | Upload missing-feature fixture | Zero missing labels | Three missing cells across three columns, affecting three records | Pass |
| MF03 | Upload missing-target fixture | Three missing labels | No missing feature values | Pass |
| MF04 | Reload baseline without restarting | Zero missing labels | No missing feature values; previous findings disappeared | Pass |

### Outcome

All four checks behaved as expected according to the developer's browser observations. The checks demonstrated target exclusion and refreshed results when switching datasets.

These results cover the tested inputs. They do not establish review-time savings or complete validation coverage.