import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="AI ETL Analytics Platform",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000/api"

st.title("🚀 AI ETL Analytics Platform")

st.markdown(
    "Upload datasets, detect schemas, clean data, and generate analytics automatically."
)

# Upload
uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv", "xlsx", "json"]
)

if uploaded_file is not None:

    files = {
        "file": uploaded_file
    }

    response = requests.post(
        f"{API_URL}/upload",
        files=files
    )

    result = response.json()

    st.success("Dataset processed successfully")

    preview_df = pd.DataFrame(
        result["data"]["preview"]
    )

    # KPI SECTION
    st.subheader("Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Rows",
            result["data"]["rows"]
        )

    with col2:
        st.metric(
            "Columns",
            len(result["data"]["columns"])
        )

    with col3:
        st.metric(
            "Missing Values",
            int(preview_df.isnull().sum().sum())
        )

    with col4:
        numeric_cols = preview_df.select_dtypes(
            include=["int64", "float64"]
        ).columns

        st.metric(
            "Numeric Columns",
            len(numeric_cols)
        )

    # DATA PREVIEW
    st.subheader("Dataset Preview")

    st.dataframe(preview_df)

    # AUTO CHARTS
    if len(numeric_cols) > 0:

        st.subheader("Auto Analytics")

        selected_col = st.selectbox(
            "Select Numeric Column",
            numeric_cols
        )

        fig, ax = plt.subplots()

        preview_df[selected_col].plot(
            kind="hist",
            bins=10,
            ax=ax
        )

        st.pyplot(fig)

    # SCHEMA SUMMARY
    st.subheader("Schema Summary")

    schema_df = pd.DataFrame(
        list(result["data"]["schema"].items()),
        columns=["Column", "Detected Type"]
    )

    st.dataframe(schema_df)

# RECENT PIPELINES
st.subheader("Recent Pipelines")

pipeline_response = requests.get(
    f"{API_URL}/pipelines"
)

pipelines = pipeline_response.json()

if isinstance(pipelines, list):

    pipeline_df = pd.DataFrame(pipelines)

    # Show latest 5 only
    pipeline_df = pipeline_df.tail(5)

    st.dataframe(
        pipeline_df[
            [
                "filename",
                "status",
                "total_rows",
                "created_at"
            ]
        ]
    )