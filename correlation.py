"""
correlation.py
----------------
Correlation matrix computation and heatmap visualization
for numeric columns.
"""

import pandas as pd
import plotly.express as px
import streamlit as st

from utils.statistics import get_numeric_columns


def get_correlation_matrix(df: pd.DataFrame, method: str = "pearson") -> pd.DataFrame:
    """
    Return the correlation matrix for numeric columns.

    Parameters
    ----------
    df : pandas.DataFrame
    method : str
        One of 'pearson', 'spearman', 'kendall'.
    """
    numeric_cols = get_numeric_columns(df)
    if len(numeric_cols) < 2:
        return pd.DataFrame()
    return df[numeric_cols].corr(method=method).round(3)


def get_top_correlations(corr_matrix: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """
    Return the top-N strongest pairwise correlations (excluding self-correlation),
    sorted by absolute value, descending.
    """
    if corr_matrix.empty:
        return pd.DataFrame()

    pairs = []
    cols = corr_matrix.columns
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            pairs.append({
                "Feature 1": cols[i],
                "Feature 2": cols[j],
                "Correlation": corr_matrix.iloc[i, j],
            })

    result = pd.DataFrame(pairs)
    if result.empty:
        return result

    result["Abs Correlation"] = result["Correlation"].abs()
    result = result.sort_values("Abs Correlation", ascending=False).head(top_n)
    return result.drop(columns="Abs Correlation").reset_index(drop=True)


def render_correlation(df: pd.DataFrame):
    """Render the full correlation section in Streamlit."""
    st.subheader("Correlation Analysis")

    numeric_cols = get_numeric_columns(df)
    if len(numeric_cols) < 2:
        st.info("Need at least 2 numeric columns to compute correlations.")
        return

    method = st.selectbox("Correlation Method", ["pearson", "spearman", "kendall"])
    corr_matrix = get_correlation_matrix(df, method=method)

    st.markdown("#### Correlation Heatmap")
    fig = px.imshow(
        corr_matrix,
        text_auto=True,
        color_continuous_scale="RdBu_r",
        zmin=-1, zmax=1,
        title=f"{method.capitalize()} Correlation Heatmap",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Top Correlated Feature Pairs")
    top_n = st.slider("Number of pairs to show", 5, 20, 10)
    st.dataframe(get_top_correlations(corr_matrix, top_n), use_container_width=True)
