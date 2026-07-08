import streamlit as st
import pandas as pd
from utils.processor import process_upload
from styles.theme import apply_theme

st.set_page_config(page_title="Forecast Pro | Analytics Platform", layout="wide", initial_sidebar_state="collapsed")
apply_theme()

# Dedicated CSS for the Landing Page
st.markdown("""
<style>
    /* Hide the sidebar and top header completely on the landing page */
    [data-testid="stSidebar"] { display: none !important; }
    [data-testid="collapsedControl"] { display: none !important; }
    header[data-testid="stHeader"] { display: none !important; }

    /* Main Container Centering & Max Width */
    .block-container {
        max-width: 1200px !important;
        padding-top: 2rem !important;
        padding-bottom: 4rem !important;
    }

    /* Hero Section */
    .hero-container {
        text-align: center;
        padding: 4rem 1rem 3rem 1rem;
        animation: fadeIn 0.8s ease-out;
    }
    .hero-logo {
        font-size: 3.5rem;
        margin-bottom: 1rem;
        background: linear-gradient(135deg, #2563EB, #7C3AED);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .hero-title {
        font-size: 3.5rem;
        font-weight: 800;
        color: #0F172A;
        letter-spacing: -0.02em;
        line-height: 1.1;
        margin-bottom: 1.5rem;
    }
    .hero-subtitle {
        font-size: 1.25rem;
        color: #475569;
        font-weight: 400;
        max-width: 700px;
        margin: 0 auto 3rem auto;
        line-height: 1.6;
    }

    /* Buttons Override */
    .stButton>button {
        border-radius: 9999px !important;
        padding: 0.75rem 2rem !important;
        font-size: 1.05rem !important;
        font-weight: 600 !important;
        height: auto !important;
        transition: all 0.2s ease !important;
        border: none !important;
    }
    .stButton>button[kind="primary"] {
        background: linear-gradient(135deg, #2563EB, #3B82F6) !important;
        color: white !important;
        box-shadow: 0 4px 14px 0 rgba(37, 99, 235, 0.39) !important;
    }
    .stButton>button[kind="primary"]:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(37, 99, 235, 0.5) !important;
    }
    .stButton>button[kind="secondary"] {
        background: #FFFFFF !important;
        color: #0F172A !important;
        border: 1px solid #E2E8F0 !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05) !important;
    }
    .stButton>button[kind="secondary"]:hover {
        transform: translateY(-2px) !important;
        border-color: #CBD5E1 !important;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1) !important;
    }

    /* Feature Cards */
    .feature-card {
        background: rgba(255, 255, 255, 0.6);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(226, 232, 240, 0.8);
        border-radius: 20px;
        padding: 2.5rem 2rem;
        height: 100%;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        cursor: default;
    }
    .feature-card:hover {
        transform: translateY(-5px);
        background: #FFFFFF;
        box-shadow: 0 20px 40px -10px rgba(0, 0, 0, 0.08);
        border-color: #CBD5E1;
    }
    .feature-icon-wrapper {
        width: 56px;
        height: 56px;
        border-radius: 16px;
        background: linear-gradient(135deg, rgba(37, 99, 235, 0.1), rgba(124, 58, 237, 0.1));
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
        margin-bottom: 1.5rem;
        color: #2563EB;
    }
    .feature-title {
        font-size: 1.25rem;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 0.75rem;
    }
    .feature-desc {
        font-size: 0.95rem;
        color: #64748B;
        line-height: 1.6;
    }

    /* Workflow Section */
    .workflow-section {
        margin: 5rem 0;
        text-align: center;
    }
    .workflow-title {
        font-size: 2rem;
        font-weight: 800;
        color: #0F172A;
        margin-bottom: 3rem;
    }
    .workflow-grid {
        display: flex;
        justify-content: space-between;
        align-items: center;
        position: relative;
        padding: 0 2rem;
    }
    .workflow-line {
        position: absolute;
        top: 40px;
        left: 10%;
        right: 10%;
        height: 2px;
        background: linear-gradient(90deg, transparent, #CBD5E1, transparent);
        z-index: 0;
    }
    .workflow-step {
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 50%;
        width: 80px;
        height: 80px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 2rem;
        z-index: 1;
        box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);
        transition: transform 0.3s ease;
    }
    .workflow-step:hover {
        transform: scale(1.1);
        border-color: #2563EB;
        color: #2563EB;
    }
    .workflow-label {
        margin-top: 1rem;
        font-weight: 600;
        color: #334155;
        font-size: 0.95rem;
    }

    /* Stats Section */
    .stat-card {
        text-align: center;
        padding: 2rem 1rem;
        background: #FFFFFF;
        border-radius: 16px;
        border: 1px solid #E2E8F0;
    }
    .stat-icon {
        font-size: 2rem;
        margin-bottom: 1rem;
        color: #3B82F6;
    }
    .stat-value {
        font-size: 1.5rem;
        font-weight: 800;
        color: #0F172A;
        margin-bottom: 0.5rem;
    }
    .stat-label {
        font-size: 0.85rem;
        color: #64748B;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    /* File Uploader Redesign */
    [data-testid="stFileUploader"] {
        background: #F8FAFC !important;
        border: 2px dashed #94A3B8 !important;
        border-radius: 24px !important;
        padding: 3rem !important;
        transition: all 0.3s ease !important;
    }
    [data-testid="stFileUploader"]:hover {
        border-color: #2563EB !important;
        background: #F1F5F9 !important;
    }
    [data-testid="stFileUploader"] small {
        font-size: 1rem !important;
        color: #475569 !important;
        font-weight: 500 !important;
    }
    [data-testid="stFileUploaderDropzoneInstructions"] > div > span {
        font-size: 1.25rem !important;
        font-weight: 600 !important;
        color: #0F172A !important;
    }

    /* Footer */
    .footer {
        margin-top: 6rem;
        padding-top: 2rem;
        border-top: 1px solid #E2E8F0;
        display: flex;
        justify-content: space-between;
        align-items: center;
        color: #94A3B8;
        font-size: 0.85rem;
    }

    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
</style>
""", unsafe_allow_html=True)


# ==================================================
# SECTION 1: HERO
# ==================================================
st.markdown("""
<div class="hero-container">
    <div class="hero-logo">⚡</div>
    <div class="hero-title">Forecast Pro</div>
    <div class="hero-subtitle">AI-powered Sales Forecasting Platform built for modern businesses. Transform raw transaction data into actionable forecasting, behavioral segmentation, and anomaly detection.</div>
</div>
""", unsafe_allow_html=True)

col_h1, col_h2, col_h3, col_h4 = st.columns([1, 1.5, 1.5, 1])
with col_h2:
    if st.button("Launch Built-in Dataset", type="primary", use_container_width=True):
        st.session_state.is_custom = False
        st.switch_page("pages/dashboard.py")
with col_h3:
    if st.button("Upload Custom Dataset", type="secondary", use_container_width=True):
        # We will scroll down or rely on the user seeing the upload section below
        pass

st.write("")
st.write("")
st.write("")

# ==================================================
# UPLOAD AREA (Streamlit Uploader styled via CSS)
# ==================================================
col_u1, col_u2, col_u3 = st.columns([1, 2, 1])
with col_u2:
    st.markdown("<h3 style='text-align: center; color: #0F172A; margin-bottom: 20px;'>Drop your data here</h3>", unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Upload CSV", type=["csv"], label_visibility="collapsed")
    if uploaded_file is not None:
        if process_upload(uploaded_file):
            st.session_state.is_custom = True
            st.switch_page("pages/dashboard.py")

st.write("")
st.write("")
st.write("")
st.write("")
st.write("")

# ==================================================
# SECTION 2: PREMIUM FEATURE CARDS
# ==================================================
col_f1, col_f2, col_f3 = st.columns(3)

with col_f1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon-wrapper">📈</div>
        <div class="feature-title">Forecasting</div>
        <div class="feature-desc">Enterprise-grade predictions mapping future revenue streams using XGBoost, Prophet, and SARIMA ensembles.</div>
    </div>
    """, unsafe_allow_html=True)

with col_f2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon-wrapper">🎯</div>
        <div class="feature-title">Product Segmentation</div>
        <div class="feature-desc">Behavioral clustering isolating key product categories using advanced K-Means and RFM analysis automatically.</div>
    </div>
    """, unsafe_allow_html=True)

with col_f3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon-wrapper">🚨</div>
        <div class="feature-title">Anomaly Detection</div>
        <div class="feature-desc">Automated Isolation Forests detecting critical outliers, fraudulent transactions, and irregular spikes in real-time.</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")
st.write("")

# ==================================================
# SECTION 3: WORKFLOW
# ==================================================
st.markdown("""
<div class="workflow-section">
    <div class="workflow-title">How It Works</div>
    <div class="workflow-grid">
        <div class="workflow-line"></div>
        <div style="text-align: center;">
            <div class="workflow-step">📂</div>
            <div class="workflow-label">Upload CSV</div>
        </div>
        <div style="text-align: center;">
            <div class="workflow-step">🧠</div>
            <div class="workflow-label">AI Analysis</div>
        </div>
        <div style="text-align: center;">
            <div class="workflow-step">⚡</div>
            <div class="workflow-label">Forecast</div>
        </div>
        <div style="text-align: center;">
            <div class="workflow-step">📊</div>
            <div class="workflow-label">Interactive Dashboard</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# ==================================================
# SECTION 4: PLATFORM HIGHLIGHTS
# ==================================================
col_s1, col_s2, col_s3, col_s4 = st.columns(4)

with col_s1:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-icon">🌍</div>
        <div class="stat-value">Universal</div>
        <div class="stat-label">Dataset Support</div>
    </div>
    """, unsafe_allow_html=True)

with col_s2:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-icon">📱</div>
        <div class="stat-value">Responsive</div>
        <div class="stat-label">UI Design</div>
    </div>
    """, unsafe_allow_html=True)

with col_s3:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-icon">🤖</div>
        <div class="stat-value">3+ Models</div>
        <div class="stat-label">Machine Learning</div>
    </div>
    """, unsafe_allow_html=True)

with col_s4:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-icon">📈</div>
        <div class="stat-value">Interactive</div>
        <div class="stat-label">Visualizations</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# ==================================================
# SECTION 5: FOOTER
# ==================================================
st.markdown("""
<div class="footer">
    <div><strong>Forecast Pro</strong> Platform</div>
    <div>Version 2.0.0 Production</div>
    <div>Powered by XGBoost & Isolation Forests</div>
</div>
""", unsafe_allow_html=True)
