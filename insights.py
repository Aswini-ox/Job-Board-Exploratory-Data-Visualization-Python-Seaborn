"""
insights.py
-------------
Auto-generates plain-language insights about the dataset by
combining signals from overview, statistics, correlation, and outliers.
"""

import pandas as pd
import streamlit as st

from utils.statistics import get_numeric_columns, get_categorical_columns
from utils.correlation import get_correlation_matrix, get_top_correlations
from utils.outliers import get_outlier_summary


def generate_insights(df: pd.DataFrame) -> list:
    """
    Return a list of plain-language insight strings about the dataset.
    """
    insights = []
    rows, cols = df.shape
    numeric_cols = get_numeric_columns(df)
    cat_cols = get_categorical_columns(df)

    insights.append(f"The dataset has **{rows:,} rows** and **{cols} columns** "
                     f"({len(numeric_cols)} numeric, {len(cat_cols)} categorical).")

    # Missing values
    missing_total = df.isnull().sum().sum()
    if missing_total > 0:
        worst_col = df.isnull().sum().idxmax()
        worst_pct = round(df[worst_col].isnull().mean() * 100, 1)
        insights.append(f"There are **{missing_total:,} missing values** overall — "
                         f"the most affected column is **'{worst_col}'** ({worst_pct}% missing).")
    else:
        insights.append("No missing values were found in the dataset.")

    # Duplicates
    dup_count = df.duplicated().sum()
    if dup_count > 0:
        insights.append(f"Found **{dup_count:,} duplicate rows** — consider removing them before modeling.")

    # Correlation
    if len(numeric_cols) >= 2:
        corr_matrix = get_correlation_matrix(df)
        top_corr = get_top_correlations(corr_matrix, top_n=1)
        if not top_corr.empty:
            f1, f2, val = top_corr.iloc[0]["Feature 1"], top_corr.iloc[0]["Feature 2"], top_corr.iloc[0]["Correlation"]
            strength = "strong" if abs(val) > 0.7 else "moderate" if abs(val) > 0.4 else "weak"
            direction = "positive" if val > 0 else "negative"
            insights.append(f"**'{f1}'** and **'{f2}'** show the strongest relationship — "
                             f"a {strength} {direction} correlation ({val}).")

    # Outliers
    if numeric_cols:
        outlier_summary = get_outlier_summary(df)
        if not outlier_summary.empty and outlier_summary.iloc[0]["Outlier Count"] > 0:
            top_outlier_col = outlier_summary.iloc[0]["Column"]
            top_outlier_pct = outlier_summary.iloc[0]["Outlier %"]
            insights.append(f"**'{top_outlier_col}'** has the most outliers "
                             f"({top_outlier_pct}% of values, IQR method).")

    # Categorical skew
    for col in cat_cols:
        value_counts = df[col].value_counts(normalize=True)
        if not value_counts.empty and value_counts.iloc[0] > 0.9:
            insights.append(f"**'{col}'** is heavily imbalanced — "
                             f"'{value_counts.index[0]}' makes up {round(value_counts.iloc[0] * 100, 1)}% of values.")

    return insights


def render_insights(df: pd.DataFrame):
    """Render the full insights section in Streamlit."""
    st.subheader("Auto-Generated Insights")

    insights = generate_insights(df)
    for point in insights:
        st.markdown(f"- {point}")
