
# Work Log

## Project: Machine Learning Coach

This document records the use of collaboration with AI tools throughout the development of Machine Learning Coach.

---

## Entry 1: Initial Project Setup

**AI Tool:** ChatGPT

**Task:** Establish the Python development environment and create the initial Streamlit application.

### AI Assistance

ChatGPT provided guidance for:

- Connecting the local project to GitHub.
- Developing template a `.gitignore` file.
- Configuring a Python virtual environment.
- Developing a template `requirements.txt`.
- Installing pandas and Streamlit.
- Providing ideas for the initial `app.py` interface.
- Running the application through Streamlit.

### Suggestions Accepted

- Use a project-specific Python virtual environment.
- Use Streamlit for the browser-based interface.
- Organize the application using a `main()` function.
- Use Git to track and publish development changes.

### Testing and Verification

- Confirmed Python version 3.14.7.
- Verified the active Python interpreter was located inside `.venv`.
- Successfully launched the Streamlit application.
- Confirmed the application opened in a web browser.
- Staged, committed, and pushed the initial application to GitHub.

### Issues Encountered

An HTTP 403 permission error initially prevented pushing changes to GitHub.

The issue was resolved, and subsequent Git operations succeeded.

### Outcome

The initial Python development environment and Streamlit application were successfully established.

The next development milestone is implementing CSV upload and dataset preview functionality.

---

## Entry 2: First Data Review Feature and Documentation Update

**Review date:** November 30, 2026

**AI tools:** ChatGPT; add specific GitHub Copilot contributions if used during this feature.

**Task:** Establish the first CSV-review workflow, reconcile development progress, and update documentation.

### Work Completed

- Added `data/sample_customers.csv` with 120 fictional customer records.
- Implemented CSV upload and reading with pandas.
- Added handling for common reading errors and files without data rows.
- Displayed dataset dimensions and the first 10 records.
- Added classification-target selection.
- Added missing-target-label counts and record references.
- Merged `feature/first-data-review-slice` through a pull request.

The developer reported merge commit `bcd8232` and a clean working tree.

### AI Assistance

ChatGPT reviewed the uploaded application, dataset, README, requirements, and work log. It identified outdated documentation, suggested controlled tests, and supplied revised README content and this log entry.

### Verification Evidence

Developer-reported observations:

- The Streamlit application launched in a browser.
- The sample dataset loaded successfully.
- The application displayed 120 rows and six columns.
- `churned` could be selected as the target.

Checks performed by ChatGPT on the uploaded files:

- Python syntax was valid.
- The dataset contained 120 rows and six columns.
- All columns had zero missing values.
- There were zero duplicate records and duplicate customer IDs.
- The target contained 99 zeros and 21 ones.

ChatGPT also created an in-memory example with missing labels for customer IDs 1005, 1040, and 1100. Reproducing the existing calculation identified three missing labels at record rows 6, 41, and 101.

That calculation check was not a Streamlit browser test. The uploaded source files were unchanged.

### Documentation Changes Proposed

- Separate implemented features from planned work.
- Replace the outdated CSV-upload milestone.
- Correct the work-log reference to `docs/work_log.md`.
- Document current limitations and distinguish reported observations from pending tests.

### Next Step

Create a separate missing-label fixture and answer key. Test it in the browser, then reload the clean baseline to check that old findings disappear.

Record actual results before marking these tests complete. Review-time savings and issue-detection targets remain unmeasured.

---

## Entry 3: Missing Target Label Testing

**Date:** November 30, 2026  
**AI tool:** ChatGPT

### Task and Assistance

ChatGPT provided instructions for creating a separate missing-label fixture, documenting its answer key, and testing the existing application. It also supplied documentation templates for recording results.

### Work Completed

- Created `data/sample_customers_missing_labels.csv`.
- Removed the `churned` values for customers 1005, 1040, and 1100.
- Created `docs/fixture_answer_key.md`.
- Confirmed that the baseline dataset had no working-tree changes before committing the fixture.
- Ran the three planned browser checks.

### Observed Results

The clean baseline reported zero missing labels. The fixture reported three missing labels at rows 6, 41, and 101. Reloading the baseline without restarting the application cleared the warning and reported zero missing labels.

All three checks passed. Detailed evidence is recorded in `docs/test_results.md`.

### Next Step

Review and merge the testing pull request, then collect initial peer feedback before adding further validation features.

---

## Entry 4: Peer Feedback and Interface Guidance

**Date:** November 30, 2026  
**AI tool:** ChatGPT

### Feedback and Decision

A peer using a Mac reported that uploading and missing-label detection worked as intended. They found the instructions generally clear but suggested brief guidance or easier navigation on the browser page.

I chose to add a usage guide, numbered sections, upload help, and an explanation of target selection.

### AI Assistance

ChatGPT helped interpret the feedback, supplied focused Streamlit code changes, and suggested regression checks and documentation.

### Verification

I confirmed that the guide appeared before upload, the numbered sections appeared in order, and the upload help tooltip worked.

I repeated the clean-baseline, missing-label-fixture, and baseline-reload checks. All behaved as expected.

Detailed feedback and verification evidence are recorded in `docs/peer_feedback.md`.

### Limitations and Next Step

The peer has not retested the updated interface, and usability improvements have not been quantified.

Next, complete the pull request review and continue with missing-feature-value validation.

---

## Entry 5: Missing Feature Value Validation

**Date:** November 30, 2026  
**AI tool:** ChatGPT

### Task and Assistance

ChatGPT supplied the missing-feature check, its integration into the Streamlit interface, and a controlled fixture specification. It also provided the complete app.py layout to clarify placement inside main().

### Implementation

- Added check_missing_features() in checks.py.
- Excluded the selected target from feature checks.
- Reported affected columns, missing counts, percentages, and record references.
- Displayed total missing cells and the number of affected records.
- Preserved uploaded data without automatic cleaning.

### Verification

I tested the clean baseline, missing-feature fixture, missing-target fixture, and baseline reload in the browser. All four checks behaved as expected.

Observed results and the tested commit are recorded in docs/test_results.md. Broader edge-case testing and review-time evaluation remain pending.

### Fixture Correction and Retesting

Reviewing the Git diff showed that the intended missing values had not been included in the original fixture commit. The deletions existed locally but had not been committed.

I committed and pushed the corrected fixture with missing values in `monthly_spend` for customer 1005, `support_contacts` for customer 1040, and `plan_type` for customer 1100.

I repeated all four browser checks against the corrected fixture. All passed, including the detailed counts, percentages, record references, target exclusion, and clearing of previous findings when reloading the baseline.

The tested commit is recorded in `docs/test_results.md`.

---

## Entry 6: Exact Duplicate Record Detection

**Date:** November 30, 2026  
**AI tool:** ChatGPT

### Task and Assistance

ChatGPT supplied a duplicate-detection function, Streamlit integration, fixture instructions, and browser checks. It explained the difference between duplicate groups, additional copies, and all participating records.

### Implementation

- Created a fixture by appending exact copies of customers 1005 and 1040 to the clean baseline.
- Added check_duplicate_records() to checks.py.
- Compared all uploaded columns using their parsed values.
- Displayed duplicate groups, additional copies, participating records, and record references.
- Reported findings without automatically removing records.

### Verification

I completed the five browser checks recorded in docs/test_results.md.

The duplicate fixture displayed two groups, two additional copies, and four participating records at rows 6, 41, 122, and 123. Existing missing-value checks remained correct, and reloading the baseline cleared the duplicate findings.

**Tested implementation commit:** `2f94b96`

### Documentation Follow-up

The duplicate-test evidence remained uncommitted when the implementation pull request was merged. This documentation update records the previously completed browser checks. The missing-feature fixture corrections documented in Entry 5 are retained.

## Entry 7: Duplicate ID Validation

ChatGPT helped design a fixture with repeated customer IDs and differences in other fields. It supplied the validation function, Streamlit integration, and browser test cases.

I added an optional ID-column selector and a findings table. The app reports each repeated ID, its occurrence count, and the affected CSV record rows.

All four browser checks passed. The duplicate-ID fixture produced two repeated IDs and zero exact duplicate records. Selecting **Skip ID check** cleared the ID findings. Results are recorded in `docs/test_results.md`.

## Entry 8: Numeric Field Validation

ChatGPT helped design the invalid-numeric fixture, write the validation function and Streamlit controls, and outline four browser checks.

I added a selector for columns expected to contain numbers. The app reports each invalid value with its column and CSV record row. Cells already recognized as missing remain in the missing-value report.

I ran all four browser checks and confirmed the results matched expectations. The findings and tested commit are recorded in `docs/test_results.md`.

## Entry 9: Target Class Distribution

ChatGPT helped write the pandas summary, connect it to Streamlit, and define the browser checks. I added a table that shows counts and percentages for each target class. Percentages use only rows with a target label.

I verified the clean baseline, missing-target fixture, single-class input, and all-missing target input in the browser. All four checks passed. The observations and tested commit are recorded in `docs/test_results.md`.

## Entry 10: Preparation Checklist Export

ChatGPT helped write the text report and connect it to Streamlit’s download button. The checklist uses the current dataset and column selections. During testing, I confirmed that the numeric section displayed **Skipped** when no columns were selected and listed the expected findings after I selected the numeric fields. The browser checks are recorded in `docs/test_results.md` against commit `22ab7b6`.