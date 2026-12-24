
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Smart Data Cleaner",
    page_icon="🧹",
    layout="wide"
)

# Application heading
st.title("🧹 Smart Excel & CSV Data Cleaner")

st.write(
    "Upload your CSV file, analyse the data, "
    "clean it and download the result."
)

# Upload CSV file
uploaded_file = st.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    # Read uploaded CSV
    df = pd.read_csv(uploaded_file)

    st.subheader("Original Data Preview")

    st.dataframe(df, use_container_width=True)

    # Display original statistics
    st.subheader("Data Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Rows", len(df))

    with col2:
        st.metric("Total Columns", len(df.columns))

    with col3:
        st.metric(
            "Duplicate Rows",
            int(df.duplicated().sum())
        )

    # Missing value report
    st.subheader("Missing Values Report")

    missing_values = df.isnull().sum()

    st.dataframe(
        missing_values.rename("Missing Values")
    )

    # Cleaning options
    st.subheader("Clean Your Data")

    remove_duplicates = st.checkbox(
        "Remove duplicate rows",
        value=True
    )

    clean_spaces = st.checkbox(
        "Remove unnecessary spaces",
        value=True
    )

    fill_missing = st.checkbox(
        "Fill missing text values with 'Unknown'",
        value=False
    )

    # Create a separate cleaned copy
    cleaned_df = df.copy()

    if clean_spaces:
        text_columns = cleaned_df.select_dtypes(
            include=["object", "string"]
        ).columns

        for column in text_columns:
            cleaned_df[column] = (
                cleaned_df[column]
                .astype("string")
                .str.strip()
            )

    if remove_duplicates:
        cleaned_df = cleaned_df.drop_duplicates()

    if fill_missing:
        text_columns = cleaned_df.select_dtypes(
            include=["object", "string"]
        ).columns

        cleaned_df[text_columns] = (
            cleaned_df[text_columns]
            .fillna("Unknown")
        )

    # Show cleaned results
    st.subheader("Cleaned Data Preview")

    st.dataframe(
        cleaned_df,
        use_container_width=True
    )

    # Show cleaning summary
    st.subheader("Cleaning Summary")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Original Rows",
            len(df)
        )

    with col2:
        st.metric(
            "Cleaned Rows",
            len(cleaned_df)
        )

    # Download cleaned CSV
    csv_data = cleaned_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Cleaned CSV",
        data=csv_data,
        file_name="cleaned_data.csv",
        mime="text/csv"
    )

else:
    st.info("Please upload a CSV file to begin.")
