from checks import (
    check_duplicate_ids,
    check_duplicate_records,
    check_missing_features,
    check_invalid_numeric_values,
    summarize_target_classes,
)
from reports import build_preparation_checklist
import pandas as pd
import streamlit as st


def main():
    st.set_page_config(
        page_title="Machine Learning Coach",
        layout="centered",
    )

    st.title("Machine Learning Coach")
    st.write(
        "Review your dataset before starting a "
        "classification modeling project."
    )

    st.subheader("How to use this app")

    st.markdown(
        "1. **Upload a dataset:** Choose a CSV file from your computer.\n"
        "2. **Choose your target:** Select the column containing the "
        "outcome you want to predict.\n"
        "3. **Review the findings:** Check for missing target labels "
        "and note the affected records."
    )

    st.subheader("1. Upload your dataset")

    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=["csv"],
        help=(
            "Use a CSV with column names in the first row and "
            "one record per row."
        ),
    )

    if uploaded_file is None:
        st.info("Upload a CSV file to preview it and check its target labels.")
        return

    try:
        data = pd.read_csv(uploaded_file)
    except (
        pd.errors.EmptyDataError,
        pd.errors.ParserError,
        UnicodeDecodeError,
        OSError,
        ValueError,
    ) as error:
        st.error(f"Could not read this CSV file: {error}")
        return

    if data.empty:
        st.error("This CSV has column headers but no data rows.")
        return

    if len(data.columns) == 0:
        st.error("This CSV does not contain any columns.")
        return

    st.subheader("Dataset profile")
    profile_col1, profile_col2 = st.columns(2)
    profile_col1.metric("Rows", len(data))
    profile_col2.metric("Columns", len(data.columns))

    st.subheader("Data preview")
    st.dataframe(data.head(10), use_container_width=True)

    st.subheader("2. Choose your target")

    st.caption(
        "The target is the outcome you want to predict. "
        "For the supplied customer datasets, select churned."
    )

    target_column = st.selectbox(
        "Select the classification target column",
        options=list(data.columns),
    )

    st.subheader("3. Review missing target labels")
    missing_mask = data[target_column].isna()
    missing_count = int(missing_mask.sum())

    if missing_count == 0:
        st.success(f"No missing labels found in `{target_column}`.")
    else:
        # CSV row 1 is the header, so the first data row is row 2.
        source_rows = (data.index[missing_mask] + 2).tolist()
        st.warning(
            f"Found {missing_count} missing label(s) in "
            f"`{target_column}`. Review CSV record row(s): "
            f"{', '.join(map(str, source_rows))}."
        )

    st.caption(
        "A missing target label needs review before classification analysis. "
        "This check does not change or remove any data."
    )

    st.subheader("4. Review missing feature values")

    if len(data.columns) == 1:
        st.info(
            "This dataset contains only the target column. "
            "There are no feature columns to check."
        )
    else:
        feature_findings = check_missing_features(data, target_column)

        if not feature_findings:
            st.success("No missing values found in the feature columns.")
        else:
            total_missing = 0
            affected_records = set()

            for finding in feature_findings:
                total_missing += finding["Missing count"]
                affected_records.update(finding["Record rows"])

            st.warning(
                f"Found {total_missing} missing feature value(s) "
                f"across {len(feature_findings)} column(s), affecting "
                f"{len(affected_records)} record(s)."
            )

            st.dataframe(
                pd.DataFrame(feature_findings),
                use_container_width=True,
            )

    st.caption(
        "Feature columns are all columns other than the selected target. "
        "Percentages use all records as the denominator. "
        "Missing values need review; the appropriate treatment depends "
        "on the field and modeling task. This check does not change data."
    )

    st.subheader("5. Review exact duplicate records")

    duplicate_results = check_duplicate_records(data)

    if duplicate_results["additional_copies"] == 0:
        st.success("No exact duplicate records found.")
    else:
        st.warning(
            "Exact duplicate records found. "
            "Review the matching records before deciding what to do."
        )

        group_col, copy_col, record_col = st.columns(3)

        group_col.metric(
            "Duplicate groups",
            duplicate_results["duplicate_groups"],
        )

        copy_col.metric(
            "Additional copies",
            duplicate_results["additional_copies"],
        )

        record_col.metric(
            "Participating records",
            duplicate_results["participating_records"],
        )

        st.dataframe(
            duplicate_results["records"],
            use_container_width=True,
        )

    st.caption(
        "Exact duplicates match across all uploaded columns as parsed "
        "from the CSV. Additional copies exclude the first occurrence "
        "in each group; participating records include it. "
        "Repeated records may be legitimate and require review. "
        "This check does not remove any data."
    )

    st.subheader("6. Check for repeated IDs")

    id_column = st.selectbox(
        "Select an ID column to check",
        options=[None, *data.columns],
        format_func=lambda column: (
            "Skip ID check" if column is None else str(column)
        ),
        help="Choose a column you expect to identify each record uniquely.",
    )

    if id_column is not None:
        id_results = check_duplicate_ids(data, id_column)

        if id_results["repeated_ids"] == 0:
            st.success(f"No repeated IDs found in `{id_column}`.")
        else:
            st.warning(
                f"Found {id_results['repeated_ids']} repeated ID(s) in "
                f"`{id_column}`, with "
                f"{id_results['additional_occurrences']} extra occurrence(s) "
                f"across {id_results['participating_records']} records."
            )

            st.dataframe(
                pd.DataFrame(id_results["findings"]),
                hide_index=True,
            )

        st.caption(
            "This check compares the parsed ID values and skips missing IDs. "
            "Review repeated IDs against what one record represents."
        )

    st.subheader("7. Check numeric fields")

    numeric_columns = st.multiselect(
        "Select columns that should contain numbers",
        options=list(data.columns),
    )

    if numeric_columns:
        numeric_findings = check_invalid_numeric_values(data, numeric_columns)

        if numeric_findings:
            st.warning(
                f"Found {len(numeric_findings)} invalid numeric value(s)."
            )
            st.dataframe(pd.DataFrame(numeric_findings), hide_index=True)
        else:
            st.success("No invalid numeric values found in the selected columns.")

        st.caption(
            "Missing values appear in the missing-values checks. "
            "Infinite values are flagged here."
        )

    st.subheader("8. Review target-class distribution")

    distribution = summarize_target_classes(data, target_column)
    class_rows = distribution["classes"]

    if not class_rows:
        st.warning(f"`{target_column}` has no labeled records to summarize.")
    else:
        if len(class_rows) == 1:
            st.warning(
                "Only one target class is present. "
                "A standard supervised classifier needs examples "
                "from at least two classes."
            )

        st.dataframe(pd.DataFrame(class_rows), hide_index=True)

        st.caption(
            f"Percentages use {distribution['labeled_count']} labeled records. "
            f"{distribution['missing_count']} missing labels were excluded. "
            "Check whether smaller classes have enough examples before "
            "splitting the data."
        )

    st.subheader("9. Download your preparation checklist")

    checklist = build_preparation_checklist(
        filename=uploaded_file.name,
        shape=data.shape,
        target_column=target_column,
        missing_target_rows=source_rows if missing_count else [],
        feature_findings=feature_findings if len(data.columns) > 1 else None,
        duplicate_results=duplicate_results,
        id_column=id_column,
        id_results=id_results if id_column is not None else None,
        numeric_columns=numeric_columns,
        numeric_findings=numeric_findings if numeric_columns else [],
        distribution=distribution,
    )

    st.download_button(
        "Download preparation checklist",
        data=checklist,
        file_name="preparation_checklist.txt",
        mime="text/plain",
    )

if __name__ == "__main__":
    main()