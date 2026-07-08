import streamlit as st
import pandas as pd
import time


def map_columns(df):
    """Smart column mapping for uploaded datasets"""
    col_mapping = {
        'Sales': ['sales', 'revenue', 'amount', 'income', 'net sales'],
        'Order Date': ['order date', 'invoice date', 'date', 'purchase date'],
        'Region': ['region', 'area', 'location', 'state', 'zone'],
        'Category': ['category', 'department', 'product category'],
        'Sub-Category': ['sub category', 'sub-category', 'product', 'item']
    }

    new_cols = {}
    for standard_col, variations in col_mapping.items():
        for col in df.columns:
            if col.lower().strip() in variations and standard_col not in new_cols.values():
                new_cols[col] = standard_col

    return df.rename(columns=new_cols)


def validate_dataset(df):
    """Validate uploaded dataset"""
    required_cols = ['Sales', 'Order Date', 'Category', 'Sub-Category', 'Region']
    missing_cols = [col for col in required_cols if col not in df.columns]

    if missing_cols:
        return False, f"Missing required mapped columns: {', '.join(missing_cols)}"
    if df.empty:
        return False, "Dataset is empty."
    if df['Sales'].dtype not in ['float64', 'int64', 'float32', 'int32']:
        return False, "Sales column must be numeric."
    return True, "Dataset validated successfully."


def process_upload(uploaded_file):
    with st.spinner("Analyzing dataset..."):
        time.sleep(1)  # Fake loading for micro-animation feel
        try:
            df = pd.read_csv(uploaded_file)
            df = map_columns(df)
            is_valid, msg = validate_dataset(df)

            if not is_valid:
                st.error(f"Validation Error: {msg}")
                return False

            st.success("Dataset successfully validated and mapped!")
            time.sleep(1)
            return True
        except Exception as e:
            st.error(f"Error processing file: {str(e)}")
            return False
