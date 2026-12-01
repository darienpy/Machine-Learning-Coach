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