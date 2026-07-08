import streamlit as st
import pandas as pd
from components.sidebar import render_sidebar
from components.header import render_header
from components.tables import render_table
from components.charts import plot_bar_chart
from utils.data_loader import load_all_data
from utils.helpers import get_best_model
from styles.theme import apply_theme
from utils.insights import generate_insights

st.set_page_config(page_title="Model Performance | Forecast Pro", layout="wide", initial_sidebar_state="expanded")
apply_theme()
render_sidebar("Models")
render_header("Model Performance")

if 'is_custom' not in st.session_state:
    st.session_state.is_custom = False

if st.session_state.is_custom:
    st.error("### Model Evaluation Pending\nCross-validation and model comparison have not been executed on the uploaded custom dataset. To view XGBoost, Prophet, and SARIMA comparison metrics, please use the built-in Superstore dataset.", icon="⚠️")
    st.stop()

generate_insights("models")

data = load_all_data()
metrics = data.get("comparison_metrics", pd.DataFrame())

if metrics.empty:
    st.warning("Comparison metrics data is missing.")
    st.stop()

best_model = get_best_model(metrics)

with st.container(border=True):
    col1, col2 = st.columns([1, 11])
    with col1:
        st.subheader("🏆")
    with col2:
        st.subheader(f"Winning Model: {best_model}")
        st.caption("Selected by automated logic (Lowest MAPE)")

st.write("")
with st.container(border=True):
    st.subheader("Algorithm Comparison Metrics")
    render_table(metrics)

st.write("")
col1, col2, col3 = st.columns(3)

if 'Model' in metrics.columns:
    if 'RMSE' in metrics.columns:
        with col1:
            with st.container(border=True):
                fig1 = plot_bar_chart(metrics.sort_values('RMSE'), 'RMSE', 'Model', 'RMSE Evaluation', orientation='h')
                fig1.update_layout(margin=dict(l=10, r=10, t=50, b=10))
                st.plotly_chart(fig1, width="stretch")

    if 'MAE' in metrics.columns:
        with col2:
            with st.container(border=True):
                fig2 = plot_bar_chart(metrics.sort_values('MAE'), 'MAE', 'Model', 'MAE Evaluation', orientation='h')
                fig2.update_layout(margin=dict(l=10, r=10, t=50, b=10))
                st.plotly_chart(fig2, width="stretch")

    if 'MAPE (%)' in metrics.columns:
        with col3:
            with st.container(border=True):
                fig3 = plot_bar_chart(metrics.sort_values('MAPE (%)'), 'MAPE (%)', 'Model', 'MAPE (%) Evaluation', orientation='h')
                fig3.update_layout(margin=dict(l=10, r=10, t=50, b=10))
                st.plotly_chart(fig3, width="stretch")
