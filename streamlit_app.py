import os

import streamlit as st

st.set_page_config(
    page_icon=":material/description:",
    layout="wide",
)

st.session_state.setdefault("document_history", [])
st.session_state.setdefault(
    "api_base_url",
    os.environ.get("DOCUMIND_API_URL", "http://127.0.0.1:8000").rstrip("/"),
)

with st.sidebar:
    st.title("DocuMind AI", icon=":material/description:")
    st.caption("PDF text extraction workspace")
    st.caption(f"API endpoint: {st.session_state.api_base_url}")
    st.caption("Session history is temporary and private to this browser session.")

page = st.navigation(
    [
        st.Page(
            "app_pages/dashboard.py",
            title="Dashboard",
            icon=":material/dashboard:",
            help="Review processing metrics, extraction activity, and recent documents.",
        ),
        st.Page(
            "app_pages/extract.py",
            title="Extract",
            icon=":material/upload_file:",
            help="Upload a PDF and extract its existing text.",
        ),
        st.Page(
            "app_pages/history.py",
            title="History",
            icon=":material/history:",
            help="Search this session's processed PDFs and download extracted results.",
        ),
    ],
    position="top",
)
page.run()
