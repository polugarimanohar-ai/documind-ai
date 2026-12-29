import json
from datetime import datetime

import streamlit as st

from ui.document_utils import text_export

documents = st.session_state.document_history

st.title("Document history", icon=":material/history:")
st.caption(
    "Search and export PDFs processed in this browser session. "
    "History is not saved after the session ends."
)

if not documents:
    st.info(
        "Your processed PDFs will appear here. Start by extracting a PDF.",
        icon=":material/info:",
    )
else:
    search_query = st.text_input(
        "Search by filename",
        type="search",
        placeholder="Enter a filename",
        key="history_search",
    ).strip().casefold()
    status_filter = st.selectbox(
        "Extraction status",
        ["All statuses", "Text extracted", "OCR review recommended"],
        key="history_status",
    )

    filtered_documents = [
        document
        for document in documents
        if search_query in document["filename"].casefold()
        and (
            status_filter == "All statuses"
            or (status_filter == "OCR review recommended")
            == document["needs_ocr"]
        )
    ]

    if not filtered_documents:
        st.info("No documents match these filters.")
    else:
        rows = [
            {
                "Document": document["filename"],
                "Processed": datetime.fromisoformat(
                    document["processed_at"]
                ).strftime("%b %d, %Y %H:%M"),
                "Pages": document["page_count"],
                "Status": "OCR review recommended"
                if document["needs_ocr"]
                else "Text extracted",
                "Size (MB)": round(document["file_size"] / (1024 * 1024), 2),
            }
            for document in filtered_documents
        ]
        st.dataframe(
            rows,
            hide_index=True,
            alt="Processed PDFs in this browser session",
        )

        document_by_id = {
            document["id"]: document for document in filtered_documents
        }
        selected_document_id = st.selectbox(
            "Choose a document to view or export",
            options=list(document_by_id),
            format_func=lambda document_id: document_by_id[document_id]["filename"],
            key="selected_history_document",
        )
        selected_document = document_by_id[selected_document_id]

        st.subheader(selected_document["filename"])
        if selected_document["needs_ocr"]:
            st.warning(
                "Some pages may need OCR. OCR is not implemented yet.",
                icon=":material/scan:",
            )

        text_column, json_column = st.columns(2)
        with text_column:
            st.download_button(
                "Download extracted text",
                data=text_export(selected_document["result"]),
                file_name="extracted_text.txt",
                mime="text/plain",
                icon=":material/download:",
                key=f"history_text_{selected_document_id}",
                width="stretch",
            )
        with json_column:
            st.download_button(
                "Download extraction JSON",
                data=json.dumps(
                    selected_document["result"],
                    ensure_ascii=False,
                    indent=2,
                ),
                file_name="extraction.json",
                mime="application/json",
                icon=":material/data_object:",
                key=f"history_json_{selected_document_id}",
                width="stretch",
            )

        for page in selected_document["result"]["pages"]:
            with st.expander(f"Page {page['page_number']} text"):
                if page["text"]:
                    st.code(page["text"], language="text")
                else:
                    st.info("No embedded text was found on this page.")
