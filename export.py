"""
export.py
-----------
Handles exporting the dataset (CSV/Excel) and generating a
downloadable text/markdown EDA summary report.
"""

import io
from datetime import datetime

import pandas as pd
import streamlit as st

from utils.overview import get_shape, get_missing_summary, get_duplicate_count
from utils.statistics import get_numeric_columns, get_categorical_columns
from utils.insights import generate_insights


def to_csv_bytes(df: pd.DataFrame) -> bytes:
    """Convert DataFrame to CSV bytes for download."""
    return df.to_csv(index=False).encode("utf-8")


def to_excel_bytes(df: pd.DataFrame) -> bytes:
    """Convert DataFrame to Excel bytes for download."""
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Data")
    return buffer.getvalue()


def generate_report_text(df: pd.DataFrame) -> str:
    """Generate a markdown-formatted EDA summary report as a string."""
    rows, cols = get_shape(df)
    numeric_cols = get_numeric_columns(df)
    cat_cols = get_categorical_columns(df)
    missing_summary = get_missing_summary(df)
    dup_count = get_duplicate_count(df)
    insights = generate_insights(df)

    lines = []
    lines.append("# Exploratory Data Analysis Report")
    lines.append(f"_Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}_\n")

    lines.append("## Dataset Overview")
    lines.append(f"- Rows: {rows:,}")
    lines.append(f"- Columns: {cols}")
    lines.append(f"- Numeric Columns: {len(numeric_cols)}")
    lines.append(f"- Categorical Columns: {len(cat_cols)}")
    lines.append(f"- Duplicate Rows: {dup_count}\n")

    lines.append("## Missing Values")
    top_missing = missing_summary[missing_summary["Missing Count"] > 0]
    if top_missing.empty:
        lines.append("No missing values found.\n")
    else:
        for _, row in top_missing.iterrows():
            lines.append(f"- {row['Column']}: {row['Missing Count']} ({row['Missing %']}%)")
        lines.append("")

    lines.append("## Key Insights")
    for point in insights:
        lines.append(f"- {point}")

    return "\n".join(lines)


def render_export(df: pd.DataFrame):
    """Render the full export section in Streamlit."""
    st.subheader("Export")

    st.markdown("#### Download Dataset")
    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            "Download as CSV",
            data=to_csv_bytes(df),
            file_name="dataset_export.csv",
            mime="text/csv",
        )
    with col2:
        st.download_button(
            "Download as Excel",
            data=to_excel_bytes(df),
            file_name="dataset_export.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )

    st.markdown("#### Download EDA Report")
    report_text = generate_report_text(df)
    st.download_button(
        "Download Report (Markdown)",
        data=report_text.encode("utf-8"),
        file_name="eda_report.md",
        mime="text/markdown",
    )

    with st.expander("Preview Report"):
        st.markdown(report_text)
