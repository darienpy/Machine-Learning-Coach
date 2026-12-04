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
**Tested commit:** 5763565  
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

## Exact Duplicate Records

**Test date:** November 30, 2026  
**Tested commit:** `2f94b96`  
**Method:** Manual testing in the local Streamlit browser interface  
**Tester:** Darien Ho  
**Selected target:** `churned`

| Test | Input or action | Observed result | Status |
|---|---|---|---|
| DR01 | Upload clean baseline | No exact duplicate records | Pass |
| DR02 | Upload duplicate-record fixture | 122 rows, six columns, two duplicate groups, two additional copies, and four participating records | Pass |
| DR03 | Upload missing-feature fixture | No exact duplicates; existing missing-feature findings remained correct | Pass |
| DR04 | Upload missing-target fixture | No exact duplicates; existing missing-label findings remained correct | Pass |
| DR05 | Reload baseline without restarting | Duplicate warning, metrics, and findings table disappeared | Pass |

### Detailed Findings

The duplicate findings table displayed record rows 6, 41, 122, and 123.

- Customer 1005 appeared at record rows 6 and 122.
- Customer 1040 appeared at record rows 41 and 123.

Record rows count the header as row 1.

### Outcome

All five browser checks behaved as expected according to the developer's observations. Duplicate counts and record references matched the answer key, and existing missing-value behavior remained correct.

These results cover the listed fixtures. Broader boundary-case testing and review-time evaluation remain pending.

## Duplicate ID Validation

**Tested commit:** 8d22b83  
**Method:** Manual testing in the local Streamlit app  
**Target:** `churned`  
**ID column:** `customer_id`

| Test | Action | Observed result | Status |
|---|---|---|---|
| ID01 | Upload the clean baseline | No repeated IDs or exact duplicate records | Pass |
| ID02 | Upload the duplicate-ID fixture | Two repeated IDs, two extra occurrences, four participating records, and zero exact duplicate records | Pass |
| ID03 | Upload the exact-duplicate fixture | Two repeated IDs and two exact duplicate groups | Pass |
| ID04 | Select **Skip ID check** | The repeated-ID warning and findings table disappeared | Pass |

The duplicate-ID fixture showed customer `1005` at CSV record rows 6 and 122, and customer `1040` at rows 41 and 123.

## Numeric Field Validation

**Tested commit:** `56ec19e`  
**Method:** Manual testing in the local Streamlit app  
**Selected fields:** `tenure_months`, `monthly_spend`, and `support_contacts`

| Test | Action | Observed result | Status |
|---|---|---|---|
| NV01 | Upload the clean baseline | No invalid numeric values | Pass |
| NV02 | Upload the invalid-numeric fixture | `unknown` in `tenure_months` at row 6, `oops` in `monthly_spend` at row 41, and `many` in `support_contacts` at row 101 | Pass |
| NV03 | Upload the missing-feature fixture | Zero invalid numeric values. Blank cells still appeared in the missing-feature report | Pass |
| NV04 | Clear all numeric selections after viewing findings | The numeric warning and findings table disappeared | Pass |

## Target Class Distribution

**Tested commit:** `98e71c1`  
**Method:** Manual testing in the local Streamlit app  
**Selected target:** `churned`

| Test | Input | Observed result | Status |
|---|---|---|---|
| CD01 | Clean baseline | 99 zeros (82.50%) and 21 ones (17.50%). All 120 records were included. | Pass |
| CD02 | Missing-target fixture | 96 zeros (82.05%) and 21 ones (17.95%). Percentages used 117 labeled records, and the three missing labels were still flagged. | Pass |
| CD03 | Single-class CSV | The only class showed 100%, and the app displayed a single-class warning. | Pass |
| CD04 | All-missing target CSV | The app warned that no labeled records were available and displayed no class table. | Pass |

## Preparation Checklist Export

**Tested commit:** `0318abf`  
**Method:** Downloaded and opened each checklist from the local Streamlit app.

| Test | Observed result | Status |
|---|---|---|
| Clean baseline | The checklist reported no data-quality findings and showed class counts of 99 and 21. | Pass |
| Invalid-numeric fixture | The checklist listed `unknown`, `oops`, and `many` at rows 6, 41, and 101. | Pass |
| ID and numeric selections cleared | Both checks were marked **Skipped**, and the previous numeric findings disappeared. | Pass |
| Missing-target fixture | The checklist listed missing labels at rows 6, 41, and 101. The class summary used 117 labeled records and excluded three. | Pass |

## Synthetic Dataset Verification

**Tester:** Darien Ho  
**Test date:** `12/3/2026`  
**Tested commit:** `22ab7b6`  
**Method:** Manual testing in the local Streamlit app

I uploaded `evaluation_A.csv` and `evaluation_B.csv` separately. For each file, I selected `churned` as the target, `customer_id` as the ID column, and `tenure_months`, `monthly_spend`, and `support_contacts` as the numeric fields. I compared the displayed findings with the evaluation kit’s scoring key.

| Dataset | Expected result | Observed result | Status |
|---|---|---|---|
| `evaluation_A.csv` | Findings match the 10 planted issues in the scoring key. | The app displayed the expected findings. | Pass |
| `evaluation_B.csv` | Findings match the 10 planted issues in the scoring key. | The app displayed the expected findings. | Pass |

Both datasets contained 124 fictional records and six columns. Each included missing target labels, missing feature values, invalid numeric entries, exact duplicates, and repeated IDs with differing details.

These checks verified the app’s findings on both synthetic datasets. The participant comparison was deferred because no participants were available. Review-time savings, participant detection rates, and participant false alarms remain unmeasured.

## Fresh Clone Verification

**Tested commit:** `4214b82`  
**Environment:** macOS, Python 3.14.7, fresh `.venv`

I cloned the published repository into a temporary folder, created a new virtual environment, ran `python -m pip install -r requirements.txt`, and launched the app with `python -m streamlit run app.py`. The Streamlit interface opened in the browser and appeared as expected.