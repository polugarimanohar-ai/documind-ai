import streamlit as st

from app.config import MAX_FILE_SIZE
from ui.api_client import ExtractionAPIError, extract_pdf
from ui.document_utils import build_document_record, text_export

st.title("Extract text", icon=":material/upload_file:")
st.caption(
    "Upload a PDF to extract text already embedded in the document. "
    "Scanned-page OCR is not available yet."
)

with st.form("pdf_extraction_form"):
    uploaded_file = st.file_uploader(
        "Choose a PDF",
        type=["pdf"],
        max_upload_size=MAX_FILE_SIZE // (1024 * 1024),
        help="PDF files up to 10 MB are supported. The API also validates the file.",
        key="pdf_upload",
    )
    submitted = st.form_submit_button(
        "Extract text",
        type="primary",
        icon=":material/text_snippet:",
    )

if submitted:
    if uploaded_file is None:
        st.error("Choose a PDF before starting extraction.")
    else:
        pdf_bytes = uploaded_file.getvalue()
        try:
            with st.spinner("Extracting text from your PDF..."):
                result = extract_pdf(
                    st.session_state.api_base_url,
                    uploaded_file.name,
                    pdf_bytes,
                )
        except ExtractionAPIError as exc:
            st.error(str(exc), icon=":material/error:")
        else:
            record = build_document_record(
                uploaded_file.name,
                pdf_bytes,
                result,
            )
            history = st.session_state.document_history
            history.insert(0, record)
            del history[25:]
            st.session_state.active_document_id = record["id"]
            st.success("Text extraction completed.")

active_document_id = st.session_state.get("active_document_id")
active_document = next(
    (
        document
        for document in st.session_state.document_history
        if document["id"] == active_document_id
    ),
    None,
)

if active_document is not None:
    st.subheader(active_document["filename"])
    metric_columns = st.columns(3)
    metric_columns[0].metric("Pages", active_document["page_count"], border=True)
    metric_columns[1].metric(
        "Extracted characters",
        f"{sum(len(page['text']) for page in active_document['result']['pages']):,}",
        border=True,
    )
    metric_columns[2].metric(
        "File size",
        f"{active_document['file_size'] / (1024 * 1024):.2f} MB",
        border=True,
    )

    if active_document["needs_ocr"]:
        st.warning(
            "Some pages have little or no embedded text. OCR is not implemented, "
            "so those pages may have incomplete extraction.",
            icon=":material/scan:",
        )
    else:
        st.badge(
            "Text extracted",
            icon=":material/check_circle:",
            color="green",
        )

    st.download_button(
        "Download extracted text",
        data=text_export(active_document["result"]),
        file_name="extracted_text.txt",
        mime="text/plain",
        icon=":material/download:",
    )

    for page in active_document["result"]["pages"]:
        with st.expander(
            f"Page {page['page_number']} text",
            expanded=page["page_number"] == 1,
        ):
            if page["text"]:
                st.code(page["text"], language="text")
            else:
                st.info("No embedded text was found on this page.")
