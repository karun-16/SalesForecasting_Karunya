import streamlit as st
import pandas as pd
from components.sidebar import render_sidebar
from components.header import render_header
from components.metrics import metric_card
from components.charts import plot_line_chart, plot_bar_chart
from utils.data_loader import load_all_data
from utils.formatting import format_currency, format_number
from utils.helpers import get_best_model
from utils.insights import generate_insights
from styles.theme import apply_theme

st.set_page_config(page_title="Dashboard | Forecast Pro", layout="wide", initial_sidebar_state="expanded")
apply_theme()
render_sidebar("Dashboard")
render_header("Executive Dashboard")

# Initialize session state for custom datasets if landed directly
if 'is_custom' not in st.session_state:
    st.session_state.is_custom = False

data = load_all_data()
sales_data = data.get("sales_data", pd.DataFrame())
monthly_sales = data.get("monthly_sales", pd.DataFrame())
product_summary = data.get("product_summary", pd.DataFrame())
anomaly_results = data.get("anomaly_results", pd.DataFrame())
comparison_metrics = data.get("comparison_metrics", pd.DataFrame())

if sales_data.empty or monthly_sales.empty:
    st.warning("Insufficient data to display dashboard. Please check data files.")
    st.stop()

generate_insights("dashboard")

col1, col2, col3, col4 = st.columns(4)

total_sales = sales_data['Sales'].sum() if 'Sales' in sales_data.columns else 0
avg_sales = sales_data['Sales'].mean() if 'Sales' in sales_data.columns else 0
max_sales = sales_data['Sales'].max() if 'Sales' in sales_data.columns else 0
min_sales = sales_data['Sales'].min() if 'Sales' in sales_data.columns else 0

with col1:
    metric_card("Total Sales", format_currency(total_sales), subtitle="All Time Revenue", icon="💰", trend="+18%")
with col2:
    metric_card("Average Order", format_currency(avg_sales), subtitle="Per Transaction", icon="📈", trend="+5.2%")
with col3:
    metric_card("Highest Sale", format_currency(max_sales), subtitle="Maximum Value", icon="🏆")
with col4:
    metric_card("Lowest Sale", format_currency(min_sales), subtitle="Minimum Value", icon="📉")

col5, col6, col7, col8 = st.columns(4)

num_products = product_summary.shape[0] if not product_summary.empty else 0
num_anomalies = anomaly_results['Anomaly_IF'].sum() if not anomaly_results.empty and 'Anomaly_IF' in anomaly_results.columns else 0
best_model = get_best_model(comparison_metrics)

if st.session_state.is_custom:
    best_model = "Awaiting Model..."
    num_anomalies = "N/A"

with col5:
    metric_card("Forecast Horizon", "12 Months", subtitle="Prediction Window", icon="🔭")
with col6:
    metric_card("Total Categories", format_number(num_products), subtitle="Active Products", icon="📦")
with col7:
    metric_card("Total Anomalies", str(num_anomalies) if st.session_state.is_custom else format_number(num_anomalies), subtitle="Detected Outliers", icon="⚠️")
with col8:
    metric_card("Active Model", best_model, subtitle="XGBoost via MAPE", icon="🧠")

st.write("")
col_chart1, col_chart2 = st.columns([2, 1])

with col_chart1:
    if not monthly_sales.empty and 'Order Date' in monthly_sales.columns and 'Sales' in monthly_sales.columns:
        with st.container(border=True):
            monthly_agg = monthly_sales.groupby('Order Date')['Sales'].sum().reset_index()
            fig1 = plot_line_chart(monthly_agg, 'Order Date', 'Sales', "Monthly Sales Trend")
            st.plotly_chart(fig1, width="stretch")

with col_chart2:
    if not product_summary.empty and 'Sub-Category' in product_summary.columns and 'Total_Sales' in product_summary.columns:
        with st.container(border=True):
            fig2 = plot_bar_chart(product_summary.sort_values('Total_Sales', ascending=False).head(5), 'Sub-Category', 'Total_Sales', "Top 5 Categories by Revenue")
            st.plotly_chart(fig2, width="stretch")
