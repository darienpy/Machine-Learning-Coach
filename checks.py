import pandas as pd

def check_missing_features(data, target_column):
    """Report missing values in columns other than the selected target."""
    findings = []

    for column in data.columns:
        if column == target_column:
            continue

        missing_mask = data[column].isna()
        missing_count = int(missing_mask.sum())

        if missing_count > 0:
            # Count parsed records, with the header counted as row 1.
            record_rows = [
                position + 2
                for position, missing in enumerate(missing_mask)
                if missing
            ]

            findings.append(
                {
                    "Feature": column,
                    "Missing count": missing_count,
                    "Missing (%)": round(
                        missing_count / len(data) * 100, 2
                    ),
                    "Record rows": record_rows,
                }
            )

    return findings

def check_duplicate_records(data):
    """Find records matching across all uploaded columns."""
    duplicate_mask = data.duplicated(keep=False)

    # Work with a copy for display; preserve the original dataset.
    duplicate_records = data.loc[duplicate_mask].copy()

    additional_copies = int(data.duplicated().sum())
    duplicate_groups = len(duplicate_records.drop_duplicates())

    record_rows = [
        position + 2
        for position, duplicate in enumerate(duplicate_mask)
        if duplicate
    ]

    duplicate_records.index = record_rows
    duplicate_records.index.name = "CSV record row"

    return {
        "duplicate_groups": duplicate_groups,
        "additional_copies": additional_copies,
        "participating_records": len(duplicate_records),
        "records": duplicate_records,
    }

def check_duplicate_ids(data, id_column):
    """Find repeated values in the selected ID column."""
    ids = data[id_column].reset_index(drop=True)
    present_ids = ids.dropna()
    repeated_ids = present_ids[present_ids.duplicated(keep=False)]

    rows_by_id = {}
    for position, identifier in repeated_ids.items():
        rows_by_id.setdefault(identifier, []).append(position + 2)

    findings = []
    for identifier, rows in rows_by_id.items():
        findings.append(
            {
                "ID": identifier,
                "Occurrences": len(rows),
                "CSV record rows": ", ".join(map(str, rows)),
            }
        )

    return {
        "findings": findings,
        "repeated_ids": len(findings),
        "additional_occurrences": len(repeated_ids) - len(findings),
        "participating_records": len(repeated_ids),
    }

def check_invalid_numeric_values(data, numeric_columns):
    """Find nonnumeric or infinite values in selected columns."""
    findings = []

    for column in numeric_columns:
        values = data[column]
        parsed = pd.to_numeric(values.astype("string"), errors="coerce")

        non_finite = parsed.isin([float("inf"), float("-inf")])
        invalid = values.notna() & (parsed.isna() | non_finite)

        for position, is_invalid in enumerate(invalid):
            if is_invalid:
                findings.append(
                    {
                        "Column": column,
                        "Invalid value": str(values.iloc[position]),
                        "CSV record row": position + 2,
                    }
                )

    return findings

def summarize_target_classes(data, target_column):
    """Summarize class counts and percentages among labeled records."""
    target = data[target_column]
    counts = target.value_counts(dropna=True)
    labeled_count = int(counts.sum())
    missing_count = int(target.isna().sum())

    class_rows = []
    for label, count in counts.items():
        count = int(count)
        class_rows.append(
            {
                "Class": str(label),
                "Count": count,
                "Percent of labeled records": round(
                    count / labeled_count * 100, 2
                ),
            }
        )

    return {
        "classes": class_rows,
        "labeled_count": labeled_count,
        "missing_count": missing_count,
    }