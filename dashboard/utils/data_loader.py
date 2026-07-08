import streamlit as st
import pandas as pd
import os
from typing import Dict
from .constants import DATA_DIR


@st.cache_data
def load_csv(filename: str) -> pd.DataFrame:
    """Loads a CSV file and returns a pandas DataFrame."""
    filepath = os.path.join(DATA_DIR, filename)
    if os.path.exists(filepath):
        try:
            df = pd.read_csv(filepath)
            if 'Unnamed: 0' in df.columns:
                df = df.drop(columns=['Unnamed: 0'])
            return df
        except Exception as e:
            st.warning(f"Error reading {filename}: {e}")
            return pd.DataFrame()
    else:
        st.warning(f"File not found: {filename}")
        return pd.DataFrame()


@st.cache_data
def load_all_data() -> Dict[str, pd.DataFrame]:
    """Loads all necessary datasets."""
    sales_data = load_csv("sales_data.csv")
    if not sales_data.empty and 'Order Date' in sales_data.columns:
        sales_data['Order Date'] = pd.to_datetime(sales_data['Order Date'])

    monthly_sales = load_csv("monthly_sales.csv")
    if not monthly_sales.empty and 'Order Date' in monthly_sales.columns:
        monthly_sales['Order Date'] = pd.to_datetime(
            monthly_sales['Order Date']
        )

    weekly_sales = load_csv("weekly_sales.csv")
    if not weekly_sales.empty and 'Order Date' in weekly_sales.columns:
        weekly_sales['Order Date'] = pd.to_datetime(
            weekly_sales['Order Date']
        )

    anomaly_results = load_csv("anomaly_results.csv")
    if not anomaly_results.empty and 'Order Date' in anomaly_results.columns:
        anomaly_results['Order Date'] = pd.to_datetime(
            anomaly_results['Order Date']
        )

    forecast_results = load_csv("forecast_results.csv")
    comparison_metrics = load_csv("comparison_metrics.csv")
    product_clusters = load_csv("product_clusters.csv")
    product_summary = load_csv("product_summary.csv")

    return {
        "sales_data": sales_data,
        "monthly_sales": monthly_sales,
        "weekly_sales": weekly_sales,
        "anomaly_results": anomaly_results,
        "forecast_results": forecast_results,
        "comparison_metrics": comparison_metrics,
        "product_clusters": product_clusters,
        "product_summary": product_summary
    }
