import streamlit as st
import datetime

def render_sidebar(current_page=""):
    with st.sidebar:
        # Header / Logo
        col1, col2 = st.columns([1, 4])
        with col1:
            st.markdown("## ⚡")
        with col2:
            st.markdown("### Forecast Pro\n*Analytics Platform*")
        
        st.write("")
        st.write("")
        
        # Navigation
        st.page_link("app.py", label="Home", icon="🏠")
        st.page_link("pages/dashboard.py", label="Dashboard", icon="📊")
        st.page_link("pages/forecasting.py", label="Forecasting", icon="📈")
        st.page_link("pages/clustering.py", label="Segmentation", icon="🎯")
        st.page_link("pages/anomalies.py", label="Anomalies", icon="🚨")
        st.page_link("pages/model_performance.py", label="Models", icon="🧠")
        st.page_link("pages/about.py", label="About", icon="ℹ️")
        
        # Spacer
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        
        # Bottom Status
        with st.container(border=True):
            st.caption("🟢 System Online")
            st.caption("v2.0.0 Production")
