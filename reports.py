def build_preparation_checklist(
    *,
    filename,
    shape,
    target_column,
    missing_target_rows,
    feature_findings,
    duplicate_results,
    id_column,
    id_results,
    numeric_columns,
    numeric_findings,
    distribution,
):
    """Create a text checklist from the checks shown in the app."""
    rows, columns = shape
    lines = [
        "Machine Learning Coach - Preparation Checklist",
        f"Dataset: {filename}",
        f"Size: {rows} records, {columns} columns",
        f"Target: {target_column}",
        "Record references count the CSV header as row 1.",
        "",
        "1. Missing target labels",
    ]

    if missing_target_rows:
        row_text = ", ".join(map(str, missing_target_rows))
        lines.append(f"[ ] Review missing target labels at rows {row_text}.")
    else:
        lines.append("No missing target labels.")

    lines.extend(["", "2. Missing feature values"])
    if feature_findings is None:
        lines.append("No feature columns to check.")
    elif not feature_findings:
        lines.append("No missing feature values.")
    else:
        for finding in feature_findings:
            row_text = ", ".join(map(str, finding["Record rows"]))
            lines.append(
                f"[ ] Review {finding['Feature']}: "
                f"{finding['Missing count']} missing "
                f"({finding['Missing (%)']:.2f}%) at rows {row_text}."
            )

    lines.extend(["", "3. Exact duplicate records"])
    if duplicate_results["duplicate_groups"]:
        row_text = ", ".join(map(str, duplicate_results["records"].index))
        lines.append(
            f"[ ] Review {duplicate_results['duplicate_groups']} duplicate groups "
            f"({duplicate_results['additional_copies']} extra copies, "
            f"{duplicate_results['participating_records']} participating records) "
            f"at rows {row_text}."
        )
    else:
        lines.append("No exact duplicate records.")

    lines.extend(["", "4. Repeated IDs"])
    if id_results is None:
        lines.append("Skipped: no ID column selected.")
    elif not id_results["findings"]:
        lines.append(f"No repeated IDs in {id_column}.")
    else:
        for finding in id_results["findings"]:
            lines.append(
                f"[ ] Verify whether {id_column} {finding['ID']} should repeat "
                f"({finding['Occurrences']} occurrences at rows "
                f"{finding['CSV record rows']})."
            )

    lines.extend(["", "5. Numeric fields"])
    if not numeric_columns:
        lines.append("Skipped: no numeric columns selected.")
    else:
        lines.append(f"Columns checked: {', '.join(numeric_columns)}")
        if not numeric_findings:
            lines.append("No invalid numeric values in the selected columns.")
        for finding in numeric_findings:
            lines.append(
                f"[ ] Verify {finding['Column']} at row "
                f"{finding['CSV record row']}: {finding['Invalid value']!r}."
            )

    lines.extend(["", "6. Target-class distribution"])
    lines.append(
        f"{distribution['labeled_count']} labeled records. "
        f"{distribution['missing_count']} missing labels excluded."
    )

    classes = distribution["classes"]
    for item in classes:
        lines.append(
            f"- {item['Class']}: {item['Count']} "
            f"({item['Percent of labeled records']:.2f}%)"
        )

    if not classes:
        lines.append("[ ] Provide target labels before preparing a classifier.")
    elif len(classes) == 1:
        lines.append("[ ] Verify the target column and check for a second class.")
    else:
        lines.append(
            "[ ] Check that smaller classes have enough examples "
            "before splitting the data."
        )

    return "\n".join(lines) + "\n"