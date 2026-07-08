import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from components.sidebar import render_sidebar
from components.header import render_header
from components.metrics import metric_card
from components.tables import render_table, download_button
from components.charts import get_base_layout, update_axes
from utils.data_loader import load_all_data
from styles.theme import apply_theme
from utils.insights import generate_insights

st.set_page_config(page_title="Anomaly Detection | Forecast Pro", layout="wide", initial_sidebar_state="expanded")
apply_theme()
render_sidebar("Anomalies")
render_header("Anomaly Detection")

if 'is_custom' not in st.session_state:
    st.session_state.is_custom = False

if st.session_state.is_custom:
    st.error("### Anomaly Engine Pending\nThe Isolation Forest algorithm has not been trained for the custom dataset uploaded. To view anomaly detection insights, please use the built-in Superstore dataset.", icon="⚠️")
    st.stop()

generate_insights("anomalies")

data = load_all_data()
anomaly_df = data.get("anomaly_results", pd.DataFrame())

if anomaly_df.empty:
    st.warning("Anomaly results data is missing.")
    st.stop()

col1, col2, col3 = st.columns(3)

if 'Anomaly_IF' in anomaly_df.columns:
    total_records = len(anomaly_df)
    anomalies_count = anomaly_df['Anomaly_IF'].sum()
    anomaly_rate = (anomalies_count / total_records) * 100 if total_records > 0 else 0
else:
    total_records = 0
    anomalies_count = 0
    anomaly_rate = 0

with col1:
    metric_card("Total Observations", str(total_records), subtitle="Scanned Records", icon="📈")
with col2:
    metric_card("Detected Anomalies", str(anomalies_count), subtitle="Isolation Forest Flags", icon="🚨", trend="+2%")
with col3:
    metric_card("Anomaly Rate", f"{anomaly_rate:.1f}%", subtitle="Percentage of Total", icon="⚠️")

st.write("")

with st.container(border=True):
    fig = go.Figure()

    if 'Order Date' in anomaly_df.columns and 'Sales' in anomaly_df.columns and 'Anomaly_IF' in anomaly_df.columns:
        normal = anomaly_df[anomaly_df['Anomaly_IF'] == False]
        anomalies = anomaly_df[anomaly_df['Anomaly_IF'] == True]

        fig.add_trace(go.Scatter(x=normal['Order Date'], y=normal['Sales'], mode='markers', name='Normal Activity', marker=dict(color='#94A3B8', size=6, opacity=0.6)))
        fig.add_trace(go.Scatter(x=anomalies['Order Date'], y=anomalies['Sales'], mode='markers', name='Detected Anomaly', marker=dict(color='#EF4444', size=10, symbol='circle', line=dict(color='#FFFFFF', width=2))))
        
    fig.update_layout(**get_base_layout("Sales Anomalies Detection (Isolation Forest)"))
    fig = update_axes(fig)
    st.plotly_chart(fig, width="stretch")

st.write("")
col_table, col_export = st.columns([3, 1])

with col_table:
    with st.container(border=True):
        if 'anomalies' in locals() and not anomalies.empty:
            st.subheader("Anomalies Data Register")
            render_table(anomalies)
        else:
            st.info("No anomalies detected or data unavailable.")

with col_export:
    with st.container(border=True):
        st.subheader("Export Anomalies")
        st.markdown("<p style='color:#64748B; font-size:0.9rem; margin-bottom:20px;'>Download flagged anomalies for compliance reporting or deeper investigation.</p>", unsafe_allow_html=True)
        if 'anomalies' in locals() and not anomalies.empty:
            download_button(anomalies, "detected_anomalies.csv", "Download Alerts")
