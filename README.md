<div align="center">

<img src="docs/hero.svg" alt="DocuMind AI: from PDF to readable text, page by page" width="100%">

<p>
<img src="https://img.shields.io/badge/Python-3.12-3b82f6?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12">
<img src="https://img.shields.io/badge/FastAPI-REST%20API-06b6d4?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
<img src="https://img.shields.io/badge/Streamlit-UI-a855f7?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
<img src="https://img.shields.io/badge/status-work%20in%20progress-f59e0b?style=for-the-badge" alt="Work in progress">
</p>

[Demo](#-demo) · [Features](#-features) · [Screenshots](#-screenshots) · [Architecture](#-architecture) · [Install](#-installation-windows-powershell) · [API](#-api) · [Deploy](#-deploy-to-render) · [Roadmap](#-roadmap)

</div>

---

## 📘 Overview

DocuMind AI is a PDF document-processing app built with FastAPI and Streamlit. Upload a PDF, extract its embedded text, review it page by page, see document statistics and download the results.

> [!IMPORTANT]
> This project is in development. OCR and AI features are **not implemented yet**. See the [roadmap](#-roadmap).

**Highlights**

- A Streamlit frontend that talks to a separate FastAPI backend
- Validation for empty, oversized, non-PDF, corrupted and password-protected files
- Pages with little or no text are flagged for OCR
- Automated API and frontend tests with pytest

## 🎬 Demo

<div align="center">
<img src="docs/demo.gif" alt="Animated walkthrough of the dashboard, upload, results, text viewer and history" width="100%">
</div>

## ✨ Features

<table>
<tr>
<td width="33%" valign="top"><h3>📊 Dashboard</h3>Documents, pages, pages flagged for OCR and characters, plus daily activity and recent documents.</td>
<td width="33%" valign="top"><h3>📤 PDF upload</h3>Upload a PDF of up to 10 MB. The API validates it again on the server.</td>
<td width="33%" valign="top"><h3>🔎 Text extraction</h3>PyMuPDF reads the text embedded in each page.</td>
</tr>
<tr>
<td valign="top"><h3>📄 Page viewer</h3>Expand any page to read or copy its text.</td>
<td valign="top"><h3>🗂️ Session history</h3>Search by filename and filter by extraction status.</td>
<td valign="top"><h3>💾 Export</h3>Download TXT after extraction, or TXT and JSON from History.</td>
</tr>
</table>

## 📸 Screenshots

### Dashboard

<div align="center">
<img src="docs/screenshots/dashboard.png" width="90%" alt="Dashboard with four statistics cards before any document is processed">
<p><em>A new session. After you process a PDF, the dashboard adds an activity chart and recent documents.</em></p>
</div>

<!-- Add docs/screenshots/dashboard-overview.png, then remove these comment marks.
<div align="center">
<img src="docs/screenshots/dashboard-overview.png" width="90%" alt="Dashboard with statistics, activity chart and recent documents">
<p><em>Session statistics after processing documents.</em></p>
</div>
-->

### PDF extraction

**1. Choose a PDF**

<div align="center">
<img src="docs/screenshots/pdf-upload.png" width="90%" alt="PDF upload form on the Extract page">
</div>

**2. Check the results**

<div align="center">
<img src="docs/screenshots/extraction-results.png" width="90%" alt="Successful extraction of an 8 page PDF with 9,097 characters">
</div>

**3. Read the text page by page**

<div align="center">
<img src="docs/screenshots/extracted-text.png" width="90%" alt="Text viewer showing the extracted text of page 1">
</div>

### History and export

<div align="center">
<img src="docs/screenshots/document-history.png" width="90%" alt="Document history with search, status filter and TXT and JSON download buttons">
<p><em>Find a processed document, then download it as TXT or JSON.</em></p>
</div>

<!-- Add docs/screenshots/document-export.png, then remove these comment marks.
<div align="center">
<img src="docs/screenshots/document-export.png" width="90%" alt="TXT and JSON export options">
</div>
-->

## 🧩 Architecture

```mermaid
flowchart TD
    U([User]) --> S[Streamlit frontend]
    S --> C[API client - HTTPX]
    C -->|POST /api/extract| F[FastAPI backend]
    F --> V[PDF validation]
    V --> P[PyMuPDF extraction]
    P --> T[Page-wise text processing]
    T --> J[Structured JSON response]
    J --> R[Streamlit results]
    R --> E[/TXT or JSON export/]

    classDef ui fill:#6d28d9,stroke:#c4b5fd,color:#fff
    classDef api fill:#0e7490,stroke:#67e8f9,color:#fff
    class S,C,R,E ui
    class F,V,P,T,J api
```

### Document-processing workflow

```mermaid
flowchart LR
    A([Upload]) --> B{Empty?}
    B -->|Yes| X1[400]
    B -->|No| C{Over 10 MB?}
    C -->|Yes| X2[413]
    C -->|No| D{PDF header?}
    D -->|No| X3[415]
    D -->|Yes| E{Readable, unlocked, 1 to 50 pages?}
    E -->|No| X4[422]
    E -->|Yes| G[Extract each page]
    G --> H{Under 20 characters?}
    H -->|Yes| I[Flag for OCR]
    H -->|No| K[Keep text]
    I --> L([JSON result])
    K --> L
```

## 🧰 Technology stack

| Layer | Tools |
|---|---|
| Language | Python 3.12 |
| Backend | FastAPI, Uvicorn, Pydantic |
| Frontend | Streamlit, Pandas |
| PDF processing | PyMuPDF |
| HTTP client | HTTPX |
| Testing | Pytest, Streamlit AppTest |
| Hosting configuration | Render |

## 📁 Project structure

```text
documind-ai/
├── app/                  # FastAPI backend
│   ├── main.py           # Routes
│   ├── config.py         # Processing limits
│   ├── schemas.py        # Pydantic models
│   └── services/
│       └── pdf_extractor.py
├── app_pages/            # Dashboard, Extract and History pages
├── ui/                   # API client and export helpers
├── tests/                # API and frontend tests
├── docs/                 # README images
├── .streamlit/config.toml
├── streamlit_app.py      # Frontend entry point
├── render.yaml
├── requirements.txt
└── pytest.ini
```

## 🚀 Installation (Windows PowerShell)

```powershell
git clone https://github.com/polugarimanohar-ai/documind-ai.git
cd documind-ai
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Start the FastAPI backend

```powershell
.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

API docs: http://127.0.0.1:8000/docs

### Start the Streamlit frontend

In a second terminal, from the project folder:

```powershell
.venv\Scripts\python.exe -m streamlit run streamlit_app.py
```

Application: http://localhost:8501

### Configuration

The frontend calls `http://127.0.0.1:8000` by default. To use another API address, set `DOCUMIND_API_URL` before starting Streamlit:

```powershell
$env:DOCUMIND_API_URL = "https://your-api.example.com"
```

## 🔌 API

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Redirects to `/docs` |
| `GET` | `/health` | Health check |
| `POST` | `/api/extract` | Extracts text from a PDF sent as the `file` field |

```powershell
curl.exe http://127.0.0.1:8000/health
curl.exe -F "file=@sample.pdf" http://127.0.0.1:8000/api/extract
```

Example response:

```json
{
  "filename": "sample.pdf",
  "page_count": 1,
  "needs_ocr": false,
  "pages": [
    { "page_number": 1, "text": "Invoice number INV-1001", "needs_ocr": false }
  ]
}
```

## 📏 Processing limits

| Limit | Value | If exceeded or invalid |
|---|---|---|
| File size | 10 MB | HTTP 413 |
| Page count | 1 to 50 | HTTP 422 |
| File type | PDF | HTTP 415 |
| Empty file | Not accepted | HTTP 400 |
| Corrupted or password-protected | Not accepted | HTTP 422 |
| OCR flag | Fewer than 20 characters on a page | Page is flagged |
| Session history | 25 recent documents | Oldest is dropped |
| Frontend request timeout | 120 seconds | An error is shown |

## 🧪 Testing

```powershell
.venv\Scripts\python.exe -m pytest -v
```

The tests cover API validation and extraction, the Streamlit pages and the API client's error handling.

## ☁️ Deploy to Render

`render.yaml` defines two web services on the free plan in Singapore:

| Service | Purpose | Health check |
|---|---|---|
| `document-extraction-api` | FastAPI backend | `/health` |
| `document-extraction-frontend` | Streamlit frontend | `/_stcore/health` |

1. Push the repository to GitHub.
2. In Render, create a new **Blueprint** and connect the repository.
3. Set `DOCUMIND_API_URL` on the frontend to the API service's HTTPS URL.
4. If you added the URL after the first deploy, redeploy the frontend.

Free services sleep when idle, so the first request can be slow. This setup is meant for demos.

## 🔒 Data storage and privacy

- History and extracted text are held only in the current Streamlit session. There is no database.
- The app does not deliberately save uploaded PDFs, though the web framework may use temporary files.
- When hosted, documents are sent to the server that runs the app.
- There is no authentication or rate limiting. **Do not upload confidential documents to a public deployment.**

## ✅ Completed

- [x] PDF upload and validation
- [x] Embedded text extraction and OCR flagging
- [x] Dashboard and page-wise viewer
- [x] Session history with search and filter
- [x] TXT and JSON export
- [x] REST API and automated tests
- [x] Render configuration

## 🧭 Roadmap

- [ ] OCR with PaddleOCR, including image uploads
- [ ] Structured AI extraction with Groq
- [ ] AI document summaries
- [ ] Extraction validation and confidence indicators
- [ ] Persistent document history
- [ ] PDF export
- [ ] Docker

## 🤝 Contributing

1. Fork the repository and create a branch.
2. Make your change and add tests for it.
3. Run `pytest` and open a pull request describing the change.

## 👨‍💻 Developer

<div align="center">

### Polugari Manohar

AI/ML Engineer | Generative AI | Agentic AI | Python Developer

<a href="https://github.com/polugarimanohar-ai"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"></a>
<a href="https://www.linkedin.com/in/polugari-manohar-2995a328b/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge" alt="LinkedIn"></a>
<a href="https://polugarimanohar-ai.github.io/"><img src="https://img.shields.io/badge/Portfolio-7c3aed?style=for-the-badge" alt="Portfolio"></a>

</div>

## 📄 License

This repository does not include a license file yet, so no reuse license is granted. PyMuPDF has its own [licensing terms](https://pymupdf.readthedocs.io/en/latest/about.html#license-and-copyright).
