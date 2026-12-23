"""
loader.py
----------
Handles data loading for the EDA Dashboard.
Supports CSV, Excel (.xlsx/.xls), and Streamlit's file_uploader widget.
"""

import pandas as pd
import streamlit as st


SUPPORTED_EXTENSIONS = ["csv", "xlsx", "xls"]


def load_file(uploaded_file):
    """
    Load a pandas DataFrame from a Streamlit UploadedFile object.

    Parameters
    ----------
    uploaded_file : streamlit.runtime.uploaded_file_manager.UploadedFile
        The file object returned by st.file_uploader().

    Returns
    -------
    pandas.DataFrame or None
        Parsed DataFrame, or None if loading failed.
    """
    if uploaded_file is None:
        return None

    file_name = uploaded_file.name.lower()

    try:
        if file_name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        elif file_name.endswith((".xlsx", ".xls")):
            df = pd.read_excel(uploaded_file)
        else:
            st.error(f"Unsupported file type: {uploaded_file.name}")
            return None

        return df

    except Exception as e:
        st.error(f"Error loading file '{uploaded_file.name}': {e}")
        return None


def load_path(file_path):
    """
    Load a pandas DataFrame directly from a file path (CSV or Excel).
    Useful for loading the bundled sample_dataset.csv without the uploader.

    Parameters
    ----------
    file_path : str

    Returns
    -------
    pandas.DataFrame or None
    """
    try:
        if file_path.lower().endswith(".csv"):
            return pd.read_csv(file_path)
        elif file_path.lower().endswith((".xlsx", ".xls")):
            return pd.read_excel(file_path)
        else:
            raise ValueError(f"Unsupported file extension for: {file_path}")
    except Exception as e:
        st.error(f"Error loading file from path '{file_path}': {e}")
        return None


def file_uploader_widget(label="Upload your dataset (CSV or Excel)", key=None):
    """
    Renders a Streamlit file uploader restricted to supported extensions
    and returns the loaded DataFrame (or None).

    Parameters
    ----------
    label : str
    key : str, optional
        Unique key for the widget (useful if used multiple times on a page).

    Returns
    -------
    pandas.DataFrame or None
    """
    uploaded_file = st.file_uploader(
        label,
        type=SUPPORTED_EXTENSIONS,
        key=key,
    )
    return load_file(uploaded_file)
