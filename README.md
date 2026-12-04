# Machine Learning Coach

Machine Learning Coach helps business analytics students review a CSV before building a classification model. Instead of checking each column by hand, students can identify common data problems, see which records need attention, and download a checklist to guide their preparation.

The app runs locally in a browser using Python, pandas, and Streamlit.

## Setup and run

Install Git and Python 3. Use Python 3.14 to match the verified environment. Fresh-clone setup and browser launch were verified on **macOS with Python 3.14.7** at commit `4214b82`.

### Get the code

```bash
git clone https://github.com/darienpy/Machine-Learning-Coach.git
cd Machine-Learning-Coach
```

### Install and launch

Run the commands for your operating system from the project folder. Both sets install the dependencies from [`requirements.txt`](requirements.txt) into a project virtual environment.

**Windows (PowerShell or Command Prompt)**

```text
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

If `py` is unavailable, check `python --version`. If it shows the Python 3 installation you want to use, replace the first command with `python -m venv .venv`. The remaining commands use the virtual environment directly, so they also work when PowerShell blocks activation scripts.

**macOS and Linux (Bash or Zsh)**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

If the browser does not open automatically, open the local URL shown in the terminal. Press **Control+C** in the terminal to stop the app.

## Try a sample

1. Upload [`data/sample_customers.csv`](data/sample_customers.csv). It contains 120 fictional customer records and six columns.
2. Select `churned` as the classification target. The distribution should show 99 records in class `0` (82.50%) and 21 in class `1` (17.50%).
3. Select `customer_id` for the optional ID check. Under **Check numeric fields**, select `tenure_months`, `monthly_spend`, and `support_contacts`.
4. To see an example with findings, upload [`data/sample_customers_invalid_numeric.csv`](data/sample_customers_invalid_numeric.csv) and confirm the same target and numeric selections. The app should flag `unknown` at row 6, `oops` at row 41, and `many` at row 101.
5. Click **Download preparation checklist** and open the text file to see the same findings and follow-up actions.

The sample and test fixtures use synthetic customer data. The [fixture answer key](docs/fixture_answer_key.md) describes the changes planted in the test files.

## What the app checks

The app shows the dataset dimensions and previews the first 10 records. The selected target, ID column, and numeric columns determine which findings appear.

| Check | What the app shows |
|---|---|
| Missing target labels | A count and the affected CSV record rows |
| Missing feature values | Counts, percentages, and affected rows for columns other than the selected target |
| Exact duplicate records | Matching rows across all columns, with separate counts for groups, extra copies, and participating records |
| Repeated IDs | IDs that occur more than once in the selected column, including when the other values differ |
| Invalid numeric values | Nonnumeric or infinite values in selected numeric fields, listed by column and record row |
| Target-class distribution | Counts and percentages among labeled records, with warnings when only one class is present or every label is missing |

The downloadable text checklist uses the current dataset and selections. It includes findings, record references, and suggested next steps. Optional checks show as **Skipped** when no columns are selected.

## Python concepts used

| Concept | Where it appears |
|---|---|
| Functions and modules | [`app.py`](app.py) uses `main()` for the interface. [`checks.py`](checks.py) contains validation functions. [`reports.py`](reports.py) uses `build_preparation_checklist()` to format the export. |
| Lists and dictionaries | `check_duplicate_ids()` in `checks.py` groups record rows by ID in a dictionary and returns findings for display. `build_preparation_checklist()` builds its output from a list of lines. |
| Loops and conditionals | `check_invalid_numeric_values()` in `checks.py` iterates through selected columns and records invalid entries. `main()` displays different messages based on the selected checks and their results. |
| File handling and exceptions | `main()` in `app.py` reads uploaded CSV files with pandas, handles common read errors, and stops with a message when the file contains no data rows. |

## Testing and evaluation

The [test results](docs/test_results.md) record the inputs, expected findings, observed browser behavior, and tested revisions. The tests cover clean data, planted issues, class-distribution edge cases, and whether results refresh when files or selections change. The log also records the checklist export and fresh-clone startup checks.

Developer verification on two additional synthetic datasets produced the expected findings. During the [peer feedback checkpoint](docs/peer_feedback.md), a tester suggested making the workflow easier to navigate. That led to a short usage guide, numbered sections, and guidance on selecting a target.

These checks show how the app behaved on the tested cases. A timed comparison with manual review was deferred, so review-time savings, participant detection rates, and participant false alarms remain unmeasured.

## Limitations

- Findings reflect the CSV values as parsed by pandas and the columns selected by the user. Confirm that an ID is meant to be unique for the dataset before acting on a repeated-ID finding.
- Record references use the position of parsed records and count the header as row 1. Blank lines and multiline fields can make these references differ from physical file line numbers.
- The class distribution describes the labels present in the file. Whether a class has enough examples depends on the modeling task and evaluation plan.
- Treat the checklist as a starting point for human review. Review and correct values separately before training a model.

## AI assistance

ChatGPT assisted with project planning, code suggestions, troubleshooting, test design, and documentation drafts. I reviewed and adapted the suggestions, ran the app and browser tests, and recorded what I observed. The [AI work log](docs/work_log.md) describes the assistance and how I checked the results.