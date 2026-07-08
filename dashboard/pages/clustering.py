import streamlit as st
import pandas as pd
import plotly.express as px
from components.sidebar import render_sidebar
from components.header import render_header
from components.metrics import metric_card
from components.tables import render_table, download_button
from components.charts import get_base_layout, update_axes
from utils.data_loader import load_all_data
from styles.theme import apply_theme
from utils.formatting import format_currency
from utils.insights import generate_insights

st.set_page_config(page_title="Product Segmentation | Forecast Pro", layout="wide", initial_sidebar_state="expanded")
apply_theme()
render_sidebar("Segmentation")
render_header("Product Segmentation")

if 'is_custom' not in st.session_state:
    st.session_state.is_custom = False

if st.session_state.is_custom:
    st.error("### Clustering Engine Pending\nThe K-Means clustering algorithm has not been trained for the custom dataset uploaded. To view product segmentation insights, please use the built-in Superstore dataset.", icon="⚠️")
    st.stop()

generate_insights("clustering")

data = load_all_data()
clusters = data.get("product_clusters", pd.DataFrame())

if clusters.empty:
    st.warning("Product clusters data is missing.")
    st.stop()

col1, col2, col3 = st.columns(3)

num_clusters = clusters['Cluster'].nunique() if 'Cluster' in clusters.columns else 0
avg_cluster_value = clusters['Total_Sales'].mean() if 'Total_Sales' in clusters.columns else 0

with col1:
    metric_card("Total Categories", str(len(clusters)), subtitle="Analyzed Segments", icon="📦")
with col2:
    metric_card("Identified Clusters", str(num_clusters), subtitle="Behavioral Groups", icon="🎯")
with col3:
    metric_card("Average Volume", format_currency(avg_cluster_value), subtitle="Per Category", icon="💵")

st.write("")
col_chart1, col_chart2 = st.columns([2, 1])

with col_chart1:
    if 'Total_Sales' in clusters.columns and 'Total_Orders' in clusters.columns and 'Cluster' in clusters.columns:
        with st.container(border=True):
            fig = px.scatter(clusters, x='Total_Orders', y='Total_Sales', color=clusters['Cluster'].astype(str),
                             hover_data=['Sub-Category'], size='Average_Order_Value' if 'Average_Order_Value' in clusters.columns else None,
                             color_discrete_sequence=["#2563EB", "#6366F1", "#10B981", "#F59E0B", "#EF4444"])
            fig.update_layout(**get_base_layout("Behavioral Cluster Mapping"))
            fig = update_axes(fig)
            st.plotly_chart(fig, width="stretch")

with col_chart2:
    if 'Cluster' in clusters.columns:
        with st.container(border=True):
            cluster_counts = clusters['Cluster'].value_counts().reset_index()
            cluster_counts.columns = ['Cluster', 'Count']
            fig2 = px.pie(cluster_counts, values='Count', names='Cluster', hole=0.6, 
                          color_discrete_sequence=["#2563EB", "#6366F1", "#10B981", "#F59E0B", "#EF4444"])
            fig2.update_layout(
                title=dict(text="Cluster Distribution", font=dict(size=16, color="#0F172A", family="Inter", weight="bold")),
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                margin=dict(l=20, r=20, t=50, b=20),
                showlegend=False
            )
            fig2.update_traces(textposition='inside', textinfo='percent+label', marker=dict(line=dict(color="#FFFFFF", width=2)))
            st.plotly_chart(fig2, width="stretch")

st.write("")
with st.container(border=True):
    st.subheader("Cluster Intelligence Data")
    render_table(clusters)
    st.write("")
    download_button(clusters, "product_clusters.csv", "Download Clustering Results")
