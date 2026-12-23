"""
visualization.py
------------------
Reusable chart-building functions using Plotly for interactive visuals.
Falls back gracefully if a column type doesn't fit the chart.
"""

import pandas as pd
import plotly.express as px
import streamlit as st

from utils.statistics import get_numeric_columns, get_categorical_columns


def render_visualization(df: pd.DataFrame):
    """Render the full visualization section in Streamlit."""
    st.subheader("Visualizations")

    numeric_cols = get_numeric_columns(df)
    cat_cols = get_categorical_columns(df)

    chart_type = st.selectbox(
        "Choose a chart type",
        ["Histogram", "Box Plot", "Scatter Plot", "Bar Chart", "Line Chart", "Pie Chart"],
    )

    if chart_type == "Histogram":
        _render_histogram(df, numeric_cols)
    elif chart_type == "Box Plot":
        _render_box_plot(df, numeric_cols, cat_cols)
    elif chart_type == "Scatter Plot":
        _render_scatter(df, numeric_cols, cat_cols)
    elif chart_type == "Bar Chart":
        _render_bar_chart(df, cat_cols, numeric_cols)
    elif chart_type == "Line Chart":
        _render_line_chart(df, numeric_cols)
    elif chart_type == "Pie Chart":
        _render_pie_chart(df, cat_cols)


def _render_histogram(df, numeric_cols):
    if not numeric_cols:
        st.info("No numeric columns available for a histogram.")
        return
    col = st.selectbox("Column", numeric_cols, key="hist_col")
    bins = st.slider("Bins", 5, 100, 30, key="hist_bins")
    fig = px.histogram(df, x=col, nbins=bins, title=f"Distribution of {col}")
    st.plotly_chart(fig, use_container_width=True)


def _render_box_plot(df, numeric_cols, cat_cols):
    if not numeric_cols:
        st.info("No numeric columns available for a box plot.")
        return
    col = st.selectbox("Numeric Column", numeric_cols, key="box_col")
    group = st.selectbox("Group by (optional)", ["None"] + cat_cols, key="box_group")
    fig = px.box(df, y=col, x=None if group == "None" else group,
                 title=f"Box Plot of {col}" + (f" by {group}" if group != "None" else ""))
    st.plotly_chart(fig, use_container_width=True)


def _render_scatter(df, numeric_cols, cat_cols):
    if len(numeric_cols) < 2:
        st.info("Need at least 2 numeric columns for a scatter plot.")
        return
    x_col = st.selectbox("X-axis", numeric_cols, key="scatter_x")
    y_col = st.selectbox("Y-axis", numeric_cols, index=min(1, len(numeric_cols) - 1), key="scatter_y")
    color = st.selectbox("Color by (optional)", ["None"] + cat_cols, key="scatter_color")
    fig = px.scatter(df, x=x_col, y=y_col, color=None if color == "None" else color,
                      title=f"{x_col} vs {y_col}")
    st.plotly_chart(fig, use_container_width=True)


def _render_bar_chart(df, cat_cols, numeric_cols):
    if not cat_cols:
        st.info("No categorical columns available for a bar chart.")
        return
    cat_col = st.selectbox("Category Column", cat_cols, key="bar_cat")
    agg_col = st.selectbox("Aggregate Column (optional, uses count if None)", ["Count"] + numeric_cols, key="bar_agg")

    if agg_col == "Count":
        data = df[cat_col].value_counts().reset_index()
        data.columns = [cat_col, "Count"]
        fig = px.bar(data, x=cat_col, y="Count", title=f"Count by {cat_col}")
    else:
        data = df.groupby(cat_col)[agg_col].mean().reset_index()
        fig = px.bar(data, x=cat_col, y=agg_col, title=f"Average {agg_col} by {cat_col}")

    st.plotly_chart(fig, use_container_width=True)


def _render_line_chart(df, numeric_cols):
    if not numeric_cols:
        st.info("No numeric columns available for a line chart.")
        return
    col = st.selectbox("Column", numeric_cols, key="line_col")
    fig = px.line(df, y=col, title=f"Line Chart of {col}")
    st.plotly_chart(fig, use_container_width=True)


def _render_pie_chart(df, cat_cols):
    if not cat_cols:
        st.info("No categorical columns available for a pie chart.")
        return
    col = st.selectbox("Column", cat_cols, key="pie_col")
    data = df[col].value_counts().reset_index()
    data.columns = [col, "Count"]
    fig = px.pie(data, names=col, values="Count", title=f"Distribution of {col}")
    st.plotly_chart(fig, use_container_width=True)
