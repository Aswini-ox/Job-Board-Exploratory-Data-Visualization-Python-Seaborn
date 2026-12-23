# Run command streamlit run app.py

"""
app.py
--------
Exploratory Data Analysis Dashboard — main Streamlit entry point.
"""

import os
import streamlit as st

from utils.loader import file_uploader_widget, load_path
from utils.overview import render_overview
from utils.statistics import render_statistics
from utils.visualization import render_visualization
from utils.correlation import render_correlation
from utils.outliers import render_outliers
from utils.insights import render_insights
from utils.export import render_export


st.set_page_config(
    page_title="EDA Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


def logo_exists():
    return os.path.exists("assets/logo.png")


def main():

    # ---------------- Sidebar ---------------- #

    with st.sidebar:

        if logo_exists():
            st.image("assets/logo.png", use_container_width=True)

        st.title("📊 EDA Dashboard")
        st.caption("Interactive Exploratory Data Analysis")

        st.divider()

        st.subheader("📂 Load Data")

        data_source = st.radio(
            "Data Source",
            (
                "Upload a File",
                "Use Sample Dataset",
            ),
        )

        if data_source == "Upload a File":
            df = file_uploader_widget()
        else:
            df = load_path("data/sample_dataset.csv")

        st.divider()

        st.subheader("🧭 Navigation")

        section = st.radio(
            "Go to",
            (
                "📊 Overview",
                "📈 Statistics",
                "📉 Visualization",
                "🔥 Correlation",
                "📌 Outliers",
                "💡 Insights",
                "📥 Export",
            ),
        )

        st.divider()

        st.markdown(
            """
            <div style='text-align:center;font-size:14px;'>
            ❤️ Developed by <br>
            <b>Murli Manohar Tiwari</b>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ---------------- Main Page ---------------- #

    st.title("📊 Exploratory Data Analysis Dashboard")

    st.markdown(
        """
Analyze your datasets effortlessly using interactive visualizations,
descriptive statistics, correlation analysis, outlier detection,
automated insights, and export features.
"""
    )

    if df is None:

        st.info(
            "👈 Upload a CSV/Excel file or choose the sample dataset from the sidebar to begin."
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Supported Formats", "CSV / Excel")

        with col2:
            st.metric("Visualization", "Interactive")

        with col3:
            st.metric("Modules", "7")

        st.markdown("---")

        st.subheader("✨ Features")

        st.markdown("""
- 📊 Dataset Overview
- 📈 Statistical Summary
- 📉 Interactive Visualizations
- 🔥 Correlation Analysis
- 📌 Outlier Detection
- 💡 Automated Insights
- 📥 Export Results
""")

        return

    # Success Message (Only)

    st.success("Dataset Loaded Successfully ✅")

    st.markdown("---")

    if section == "📊 Overview":
        render_overview(df)

    elif section == "📈 Statistics":
        render_statistics(df)

    elif section == "📉 Visualization":
        render_visualization(df)

    elif section == "🔥 Correlation":
        render_correlation(df)

    elif section == "📌 Outliers":
        render_outliers(df)

    elif section == "💡 Insights":
        render_insights(df)

    elif section == "📥 Export":
        render_export(df)

    st.markdown("---")

    st.caption(
        "Developed by Murli Manohar Tiwari | Python • Pandas • Plotly • Streamlit"
    )


if __name__ == "__main__":
    main()