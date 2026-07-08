import streamlit as st

def render_table(df, title=None):
    if title:
        st.markdown(f"**{title}**")
    
    st.dataframe(
        df,
        hide_index=True,
        width="stretch"
    )

def download_button(df, filename, label="Download CSV"):
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label=label,
        data=csv,
        file_name=filename,
        mime='text/csv',
        width="stretch"
    )
