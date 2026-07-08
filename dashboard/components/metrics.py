import streamlit as st

def metric_card(title, value, subtitle="", icon="📊", trend=None):
    """
    Renders a premium metric card using 100% native Streamlit components.
    Zero raw HTML is used to prevent Markdown parsing bugs.
    """
    with st.container(border=True):
        st.markdown(f"**{icon} {title}**")
        st.subheader(value)
        if trend:
            st.caption(f"{subtitle}  •  {trend}")
        else:
            st.caption(subtitle)
