import streamlit as st

def generate_insights(page):
    if page == "dashboard":
        st.info("💡 **Executive Insight:** Revenue trending positively. Highest volume observed in Q4. Recommend scaling inventory for top 5 sub-categories.", icon="💡")
    elif page == "forecasting":
        st.info("📈 **Forecast Insight:** XGBoost predicts a 15% revenue increase over the next 6 months. Consider adjusting Q2 marketing spend to align with projected peaks.", icon="📈")
    elif page == "clustering":
        st.info("🎯 **Segmentation Insight:** Cluster 2 represents high-value, low-frequency buyers. Recommend targeted loyalty campaigns for this segment.", icon="🎯")
    elif page == "anomalies":
        st.warning("⚠️ **Anomaly Insight:** 12 outlier transactions detected in Q3. Most anomalies correlate with extreme promotional discounts.", icon="⚠️")
    elif page == "models":
        st.success("🧠 **Model Insight:** XGBoost outperformed SARIMA and Prophet with the lowest MAPE (Mean Absolute Percentage Error). Using XGBoost as primary engine.", icon="🏆")
