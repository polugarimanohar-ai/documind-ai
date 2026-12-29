from collections import Counter
from datetime import datetime

import pandas as pd
import streamlit as st

documents = st.session_state.document_history

st.title("Dashboard", icon=":material/dashboard:")
st.caption("A snapshot of PDF processing in this browser session.")

total_pages = sum(document["page_count"] for document in documents)
pages_flagged_for_ocr = sum(
    page["needs_ocr"]
    for document in documents
    for page in document["result"]["pages"]
)
extracted_characters = sum(
    len(page["text"])
    for document in documents
    for page in document["result"]["pages"]
)

with st.container(horizontal=True):
    st.metric("Documents processed", len(documents), border=True)
    st.metric("Pages processed", total_pages, border=True)
    st.metric("Pages flagged for OCR", pages_flagged_for_ocr, border=True)
    st.metric("Characters extracted", f"{extracted_characters:,}", border=True)

if not documents:
    st.info(
        "No PDFs processed in this session yet. Open the Extract page to get started.",
        icon=":material/info:",
    )
else:
    st.subheader("Processing activity")
    daily_counts = Counter(
        datetime.fromisoformat(document["processed_at"]).date().isoformat()
        for document in documents
    )
    activity = pd.DataFrame(
        [
            {"Date": date, "Documents": count}
            for date, count in sorted(daily_counts.items())
        ]
    )
    st.echarts_chart(
        {
            "dataset": {"source": activity},
            "tooltip": {"trigger": "axis"},
            "xAxis": {"type": "category"},
            "yAxis": {"type": "value", "minInterval": 1},
            "series": [
                {
                    "type": "bar",
                    "encode": {"x": "Date", "y": "Documents"},
                    "barMaxWidth": 48,
                }
            ],
        },
        alt="PDFs processed per day in this browser session",
    )

    st.subheader("Recent documents")
    recent_documents = [
        {
            "Document": document["filename"],
            "Processed": datetime.fromisoformat(
                document["processed_at"]
            ).strftime("%b %d, %Y %H:%M"),
            "Pages": document["page_count"],
            "Status": "OCR review recommended"
            if document["needs_ocr"]
            else "Text extracted",
            "Characters": sum(
                len(page["text"]) for page in document["result"]["pages"]
            ),
        }
        for document in documents[:5]
    ]
    st.dataframe(
        recent_documents,
        hide_index=True,
        alt="Most recently processed PDFs and their extraction status",
    )

st.caption(
    "OCR is not available yet. Pages with little or no embedded text are flagged "
    "for review; the app does not run OCR on them."
)
