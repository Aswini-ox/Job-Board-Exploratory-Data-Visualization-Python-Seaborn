"""
overview.py
------------
Provides a high-level overview of the loaded dataset:
shape, column dtypes, head/tail preview, missing values,
duplicate rows, and memory usage.
"""

import pandas as pd
import streamlit as st


def get_shape(df: pd.DataFrame) -> tuple:
    """Return (rows, columns) of the DataFrame."""
    return df.shape


def get_dtypes(df: pd.DataFrame) -> pd.DataFrame:
    """Return a DataFrame listing each column and its dtype."""
    return pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values,
    })


def get_missing_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return a DataFrame summarizing missing values per column:
    count and percentage.
    """
    missing_count = df.isnull().sum()
    missing_percent = (missing_count / len(df) * 100).round(2)

    summary = pd.DataFrame({
        "Column": df.columns,
        "Missing Count": missing_count.values,
        "Missing %": missing_percent.values,
    })
    return summary.sort_values("Missing Count", ascending=False).reset_index(drop=True)


def get_duplicate_count(df: pd.DataFrame) -> int:
    """Return the number of fully duplicated rows."""
    return int(df.duplicated().sum())


def get_memory_usage(df: pd.DataFrame) -> str:
    """Return total memory usage of the DataFrame as a human-readable string."""
    total_bytes = df.memory_usage(deep=True).sum()
    for unit in ["B", "KB", "MB", "GB"]:
        if total_bytes < 1024:
            return f"{total_bytes:.2f} {unit}"
        total_bytes /= 1024
    return f"{total_bytes:.2f} TB"


def render_overview(df: pd.DataFrame):
    """
    Render the full overview section in Streamlit:
    shape, dtypes, missing values, duplicates, memory usage,
    and head/tail preview.
    """
    st.subheader("Dataset Overview")

    rows, cols = get_shape(df)
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Rows", f"{rows:,}")
    col2.metric("Columns", f"{cols:,}")
    col3.metric("Duplicate Rows", get_duplicate_count(df))
    col4.metric("Memory Usage", get_memory_usage(df))

    st.markdown("#### Column Data Types")
    st.dataframe(get_dtypes(df), use_container_width=True)

    st.markdown("#### Missing Values Summary")
    st.dataframe(get_missing_summary(df), use_container_width=True)

    st.markdown("#### Preview")
    tab1, tab2 = st.tabs(["Head (first 5 rows)", "Tail (last 5 rows)"])
    with tab1:
        st.dataframe(df.head(), use_container_width=True)
    with tab2:
        st.dataframe(df.tail(), use_container_width=True)
