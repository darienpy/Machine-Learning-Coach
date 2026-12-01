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