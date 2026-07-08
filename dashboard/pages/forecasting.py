import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from components.sidebar import render_sidebar
from components.header import render_header
from components.tables import render_table, download_button
from components.charts import get_base_layout, update_axes
from utils.data_loader import load_all_data
from styles.theme import apply_theme
from components.metrics import metric_card
from utils.helpers import get_best_model
from utils.formatting import format_currency
from utils.insights import generate_insights

st.set_page_config(page_title="Forecasting | Forecast Pro", layout="wide", initial_sidebar_state="expanded")
apply_theme()
render_sidebar("Forecasting")
render_header("Sales Forecasting")

if 'is_custom' not in st.session_state:
    st.session_state.is_custom = False

if st.session_state.is_custom:
    st.error("### Model Execution Pending\nThe XGBoost model file could not be located for the custom dataset uploaded. In a production environment, the dataset would be forwarded to the training pipeline for inference. To view forecasting results, please use the built-in Superstore dataset.", icon="⚠️")
    st.stop()

generate_insights("forecasting")

data = load_all_data()
weekly_sales = data.get("weekly_sales", pd.DataFrame())
forecast_results = data.get("forecast_results", pd.DataFrame())
comparison_metrics = data.get("comparison_metrics", pd.DataFrame())

if forecast_results.empty:
    st.warning("Forecast results data is missing.")
    st.stop()

col1, col2, col3 = st.columns(3)
best_model = get_best_model(comparison_metrics)
total_forecast = forecast_results['Forecast Sales'].sum() if 'Forecast Sales' in forecast_results.columns else 0

with col1:
    metric_card("Prediction Window", "12 Months", subtitle="Forecast Horizon", icon="📅")
with col2:
    metric_card("Active Model", best_model, subtitle="Selected via MAPE", icon="🧠")
with col3:
    metric_card("Projected Total", format_currency(total_forecast), subtitle="Sum of Forecast", icon="📈")

st.write("")

with st.container(border=True):
    fig = go.Figure()
    if not weekly_sales.empty and 'Order Date' in weekly_sales.columns and 'Sales' in weekly_sales.columns:
        fig.add_trace(go.Scatter(x=weekly_sales['Order Date'], y=weekly_sales['Sales'], name='Historical Sales', line=dict(color='#94A3B8')))

    if 'Forecast Sales' in forecast_results.columns:
        if not weekly_sales.empty and 'Order Date' in weekly_sales.columns:
            last_date = weekly_sales['Order Date'].max()
            future_dates = pd.date_range(start=last_date, periods=len(forecast_results)+1, freq='W')[1:]
        else:
            future_dates = forecast_results.index

        fig.add_trace(go.Scatter(x=future_dates, y=forecast_results['Forecast Sales'], name='Forecasted Sales', line=dict(color='#2563EB', dash='dot', width=3)))

        if 'Actual Sales' in forecast_results.columns:
            fig.add_trace(go.Scatter(x=future_dates, y=forecast_results['Actual Sales'], name='Actual Sales (Test Set)', line=dict(color='#10B981', width=2)))

    fig.update_layout(**get_base_layout("Sales Predictions vs Actuals (XGBoost)"))
    fig = update_axes(fig)
    st.plotly_chart(fig, width="stretch")

st.write("")
col4, col5 = st.columns([2, 1])

with col4:
    with st.container(border=True):
        st.subheader("Forecast Details")
        render_table(forecast_results)

with col5:
    with st.container(border=True):
        st.subheader("Export Center")
        st.markdown("<p style='color:#64748B; font-size:0.9rem; margin-bottom:20px;'>Download the generated forecast results for integration into downstream reporting systems.</p>", unsafe_allow_html=True)
        download_button(forecast_results, "forecast_results.csv", "Download CSV")
