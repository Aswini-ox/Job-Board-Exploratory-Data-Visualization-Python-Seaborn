"""
statistics.py
--------------
Descriptive statistics for numeric and categorical columns.
"""

import pandas as pd
import numpy as np
import streamlit as st


def get_numeric_columns(df: pd.DataFrame) -> list:
    return df.select_dtypes(include=np.number).columns.tolist()


def get_categorical_columns(df: pd.DataFrame) -> list:
    return df.select_dtypes(include=["object", "category", "bool"]).columns.tolist()


def get_numeric_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Return describe() table (transposed) plus skew and kurtosis for numeric columns."""
    numeric_cols = get_numeric_columns(df)
    if not numeric_cols:
        return pd.DataFrame()

    summary = df[numeric_cols].describe().T
    summary["skew"] = df[numeric_cols].skew()
    summary["kurtosis"] = df[numeric_cols].kurtosis()
    return summary.round(3)


def get_categorical_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Return unique count, top value, and top value frequency for categorical columns."""
    cat_cols = get_categorical_columns(df)
    if not cat_cols:
        return pd.DataFrame()

    rows = []
    for col in cat_cols:
        value_counts = df[col].value_counts()
        rows.append({
            "Column": col,
            "Unique Values": df[col].nunique(),
            "Top Value": value_counts.index[0] if not value_counts.empty else None,
            "Top Frequency": int(value_counts.iloc[0]) if not value_counts.empty else 0,
            "Missing": int(df[col].isnull().sum()),
        })
    return pd.DataFrame(rows)


def get_value_counts(df: pd.DataFrame, column: str, top_n: int = 10) -> pd.DataFrame:
    """Return top-N value counts for a single categorical column."""
    counts = df[column].value_counts().head(top_n).reset_index()
    counts.columns = [column, "Count"]
    return counts


def render_statistics(df: pd.DataFrame):
    """Render the full statistics section in Streamlit."""
    st.subheader("Descriptive Statistics")

    numeric_cols = get_numeric_columns(df)
    cat_cols = get_categorical_columns(df)

    st.markdown("#### Numeric Columns Summary")
    if numeric_cols:
        st.dataframe(get_numeric_summary(df), use_container_width=True)
    else:
        st.info("No numeric columns found in the dataset.")

    st.markdown("#### Categorical Columns Summary")
    if cat_cols:
        st.dataframe(get_categorical_summary(df), use_container_width=True)

        selected_col = st.selectbox("Explore value counts for a column", cat_cols)
        if selected_col:
            st.dataframe(get_value_counts(df, selected_col), use_container_width=True)
    else:
        st.info("No categorical columns found in the dataset.")
