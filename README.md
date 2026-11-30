# Machine Learning Coach

A Python and Streamlit application that helps business analytics students review tabular datasets before classification modeling.

## Purpose and Value

Machine Learning Coach identifies common data issues and explains why they need attention. Its intended benefit is faster dataset review and more consistent problem detection.

The application supports preparation decisions. Passing its checks does not guarantee that a dataset is ready for modeling.

## Implemented Features

- Upload a CSV file through a browser interface.
- Handle common CSV-reading errors and files without data rows.
- Display the dataset's row and column counts.
- Preview the first 10 records.
- Select a classification target column.
- Identify missing target labels and report their count and record references.
- Review uploaded data without modifying it.

## Planned Features

- Check missing feature values.
- Identify duplicate records and duplicate selected IDs.
- Validate fields the user identifies as numeric.
- Summarize target-class distributions.
- Provide additional explanations and preparation recommendations.
- Export a dataset preparation checklist.

## Technologies

- Python — reported local version: 3.14.7
- pandas
- Streamlit
- Git and GitHub
- Visual Studio Code

Tested pandas and Streamlit versions will be recorded as development continues.

## Installation

Clone the repository and open its folder:

```bash
git clone https://github.com/darienpy/Machine-Learning-Coach.git
cd Machine-Learning-Coach
```

Create and activate a virtual environment on macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

From the project folder, with the virtual environment activated:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal. Stop the application with Control + C.

## Sample Dataset

`data/sample_customers.csv` contains 120 fictional customer records and six columns:

- `customer_id`
- `tenure_months`
- `monthly_spend`
- `support_contacts`
- `plan_type`
- `churned`

For the sample workflow, select `churned` as the classification target.

The supplied baseline contains no missing values, duplicate records, or duplicate customer IDs. Its target contains 99 zeros and 21 ones.

Keep the baseline unchanged. Separate test fixtures will contain deliberate issues with documented expected results.

## Usage

1. Upload a synthetic CSV.
2. Review its dimensions and preview.
3. Select the intended target column.
4. Review missing-label findings and affected record references.

## Current Testing Status

The developer reported successfully launching the application and loading the sample with 120 rows and six columns.

A separate inspection confirmed the baseline dataset's counts and absence of missing values. Controlled browser testing of deliberately missing target labels is the next step.

## Evaluation Plan

Primary measures are dataset review time and detection of known issues. False alarms will also be recorded; understanding of explanations may be evaluated if time allows.

Evaluation will use synthetic datasets and predefined answer keys. Performance targets remain unmeasured.

## Current Limitations

- Only missing-target-label validation is implemented.
- The target selector initially defaults to the first column; users must choose the intended target.
- Missing-label detection uses pandas' parsed missing values. Whitespace-only labels require further testing and a defined policy.
- Record references use the parsed row position plus two, counting the header as row one. They may differ from physical file line numbers when blank lines or multiline fields occur.
- The application does not train models, automatically clean data, or export reports yet.

## Development Workflow

Complete a focused change, test it, review the diff, stage relevant files, commit, and push. Use feature branches and pull requests for feature development, with merged work maintained on `main`.

## AI Assistance

ChatGPT and GitHub Copilot are coding assistants. Their suggestions require review and verification.

Meaningful assistance, accepted or modified suggestions, and verification activities are recorded in `docs/work_log.md`.

## Next Milestone

Create a controlled missing-label fixture and answer key, verify the findings in the browser, and record actual test results before adding further validation.