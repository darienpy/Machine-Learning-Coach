from checks import check_duplicate_records, check_missing_features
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

if __name__ == "__main__":
    main()