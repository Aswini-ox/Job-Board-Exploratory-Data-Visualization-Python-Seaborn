"""
outliers.py
-------------
Outlier detection using IQR and Z-score methods, with
visual inspection via box plots.
"""

import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st

from utils.statistics import get_numeric_columns


def detect_outliers_iqr(df: pd.DataFrame, column: str, multiplier: float = 1.5) -> pd.DataFrame:
    """Return rows flagged as outliers in `column` using the IQR method."""
    q1 = df[column].quantile(0.25)
    q3 = df[column].quantile(0.75)
    iqr = q3 - q1
    lower_bound = q1 - multiplier * iqr
    upper_bound = q3 + multiplier * iqr
    return df[(df[column] < lower_bound) | (df[column] > upper_bound)]


def detect_outliers_zscore(df: pd.DataFrame, column: str, threshold: float = 3.0) -> pd.DataFrame:
    """Return rows flagged as outliers in `column` using the Z-score method."""
    col_data = df[column].dropna()
    z_scores = (col_data - col_data.mean()) / col_data.std(ddof=0)
    outlier_index = z_scores[z_scores.abs() > threshold].index
    return df.loc[outlier_index]


def get_outlier_summary(df: pd.DataFrame, method: str = "iqr", multiplier: float = 1.5, threshold: float = 3.0) -> pd.DataFrame:
    """Return a summary table of outlier counts per numeric column."""
    numeric_cols = get_numeric_columns(df)
    rows = []
    for col in numeric_cols:
        if method == "iqr":
            outliers = detect_outliers_iqr(df, col, multiplier)
        else:
            outliers = detect_outliers_zscore(df, col, threshold)
        rows.append({
            "Column": col,
            "Outlier Count": len(outliers),
            "Outlier %": round(len(outliers) / len(df) * 100, 2) if len(df) else 0,
        })
    return pd.DataFrame(rows).sort_values("Outlier Count", ascending=False).reset_index(drop=True)


def render_outliers(df: pd.DataFrame):
    """Render the full outlier detection section in Streamlit."""
    st.subheader("Outlier Detection")

    numeric_cols = get_numeric_columns(df)
    if not numeric_cols:
        st.info("No numeric columns available for outlier detection.")
        return

    method = st.radio("Detection Method", ["IQR", "Z-Score"], horizontal=True)

    if method == "IQR":
        multiplier = st.slider("IQR Multiplier", 1.0, 3.0, 1.5, 0.1)
        summary = get_outlier_summary(df, method="iqr", multiplier=multiplier)
    else:
        threshold = st.slider("Z-Score Threshold", 1.0, 5.0, 3.0, 0.1)
        summary = get_outlier_summary(df, method="zscore", threshold=threshold)

    st.markdown("#### Outlier Summary (All Numeric Columns)")
    st.dataframe(summary, use_container_width=True)

    st.markdown("#### Inspect a Column")
    selected_col = st.selectbox("Select column", numeric_cols)
    fig = px.box(df, y=selected_col, points="outliers", title=f"Box Plot: {selected_col}")
    st.plotly_chart(fig, use_container_width=True)

    if method == "IQR":
        outlier_rows = detect_outliers_iqr(df, selected_col, multiplier)
    else:
        outlier_rows = detect_outliers_zscore(df, selected_col, threshold)

    st.markdown(f"#### Flagged Rows ({len(outlier_rows)})")
    st.dataframe(outlier_rows, use_container_width=True)
