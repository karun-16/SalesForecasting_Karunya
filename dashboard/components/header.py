import streamlit as st
import datetime

def render_header(page_title):
    current_date = datetime.datetime.now().strftime("%B %d, %Y")
    
    with st.container(border=True):
        col1, col2 = st.columns([3, 1])
        with col1:
            st.caption(f"Overview / **{page_title}**")
            st.subheader(page_title)
        with col2:
            st.caption(f"{current_date}  •  🟢 Operational")
