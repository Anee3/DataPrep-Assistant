import pandas as pd

# Remove duplicate rows
def remove_duplicates(df):
    return df.drop_duplicates()

# Fill missing values with median for numeric columns
def fill_missing_values(df):
    numeric_cols = df.select_dtypes(include=['number']).columns
    df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
    return df

# Standardize column names
def standardize_columns(df):
    df.columns = df.columns.str.lower().str.replace(" ", "_")
    return df

# Generate data quality report
def data_quality_report(df):
    report = {
        "missing_values": df.isnull().sum(),
        "duplicates": df.duplicated().sum(),
        "data_types": df.dtypes
    }
    return report