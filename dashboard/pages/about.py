import streamlit as st
from components.sidebar import render_sidebar
from components.header import render_header
from styles.theme import apply_theme

st.set_page_config(page_title="About | Forecast Pro", layout="wide", initial_sidebar_state="expanded")
apply_theme()
render_sidebar("About")
render_header("About Forecast Pro")

with st.container(border=True):
    st.markdown("""
    ### ⚡ Forecast Pro
    
    A professional, enterprise-grade Sales Forecasting Analytics Platform designed to provide actionable intelligence from raw transaction data.

    #### 🚀 Core Capabilities
    * **Sales Forecasting:** Utilizes XGBoost, Prophet, and SARIMA to predict future revenue streams.
    * **Product Segmentation:** Applies K-Means clustering to identify behavioral product groups.
    * **Anomaly Detection:** Employs Isolation Forest algorithms to flag abnormal sales patterns automatically.

    #### 🛠️ Technology Stack
    * **Frontend:** Streamlit 
    * **Visualizations:** Plotly Express & Graph Objects
    * **Machine Learning:** Scikit-Learn, XGBoost, Prophet, Statsmodels
    * **Data Processing:** Pandas, NumPy
    
    #### 💼 Usage
    This platform can be initialized using the pre-processed Superstore dataset or by securely uploading custom CSV files. The internal engine will automatically infer data types, apply appropriate transformations, and route the data through the predictive pipelines.
    """)
    
    st.write("")
    st.info("System Architecture: v2.0.0 Production Build", icon="ℹ️")
