import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="DataPrep Assistant",
    page_icon="🧹",
    layout="wide"
)

st.title("🧹 DataPrep Assistant")
st.subheader("Smart Data Cleaning Tool")

# Upload dataset
uploaded_file = st.file_uploader("Upload CSV Dataset", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    # Detect new uploaded file
    if "last_file" not in st.session_state:
        st.session_state.last_file = uploaded_file.name
        st.session_state.cleaned_df = df.copy()

    if uploaded_file.name != st.session_state.last_file:
        st.session_state.cleaned_df = df.copy()
        st.session_state.last_file = uploaded_file.name

    cleaned_df = st.session_state.cleaned_df

    # Dataset preview
    st.write("### Dataset Preview")
    st.dataframe(cleaned_df.head())

    # Dataset metrics
    st.write("### Dataset Metrics")

    rows = cleaned_df.shape[0]
    cols = cleaned_df.shape[1]
    missing = cleaned_df.isnull().sum().sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("Rows", rows)
    col2.metric("Columns", cols)
    col3.metric("Missing Values", missing)

    # Data quality report
    st.write("### Data Quality Report")

    st.write("#### Missing Values per Column")
    st.dataframe(cleaned_df.isnull().sum())

    duplicates = cleaned_df.duplicated().sum()

    st.write("#### Duplicate Rows")
    st.write(duplicates)

    st.write("#### Column Data Types")
    st.dataframe(cleaned_df.dtypes)

    # Cleaning suggestions
    st.write("### Cleaning Suggestions")

    for column in cleaned_df.columns:
        missing_count = cleaned_df[column].isnull().sum()
        if missing_count > 0:
            st.warning(f"Column '{column}' has {missing_count} missing values. Consider filling or dropping them.")

    if duplicates > 0:
        st.warning(f"The dataset contains {duplicates} duplicate rows. Consider removing duplicates.")

    # Cleaning options
    st.write("### Cleaning Options")

    col1, col2, col3, col4 = st.columns(4)

    if col1.button("Remove Duplicate Rows"):
        st.session_state.cleaned_df = cleaned_df.drop_duplicates()
        st.success("Duplicate rows removed!")

    if col2.button("Fill Missing Values (Median)"):
        st.session_state.cleaned_df = cleaned_df.fillna(
            cleaned_df.median(numeric_only=True)
        )
        st.success("Missing numeric values filled!")

    if col3.button("Standardize Column Names"):
        cleaned_df.columns = cleaned_df.columns.str.lower().str.replace(" ", "_")
        st.session_state.cleaned_df = cleaned_df
        st.success("Column names standardized!")

    if col4.button("Reset Dataset"):
        st.session_state.cleaned_df = df.copy()
        st.success("Dataset reset to original!")

    # Updated preview
    st.write("### Updated Dataset Preview")
    st.dataframe(st.session_state.cleaned_df.head())

    # Visualization
    st.write("### Data Visualization")

    column = st.selectbox(
        "Select a column to visualize",
        st.session_state.cleaned_df.columns
    )

    if st.session_state.cleaned_df[column].dtype != "object":

        fig = px.histogram(
            st.session_state.cleaned_df,
            x=column,
            title=f"Distribution of {column}"
        )

        st.plotly_chart(fig)

    else:

        counts = st.session_state.cleaned_df[column].value_counts().reset_index()
        counts.columns = [column, "count"]

        fig = px.bar(
            counts,
            x=column,
            y="count",
            title=f"Count of {column}"
        )

        st.plotly_chart(fig)

    # Download cleaned dataset
    st.write("### Download Cleaned Dataset")

    csv = st.session_state.cleaned_df.to_csv(index=False)

    st.download_button(
        label="Download Cleaned Data",
        data=csv,
        file_name="cleaned_dataset.csv",
        mime="text/csv"
    )