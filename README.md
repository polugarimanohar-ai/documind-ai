 <div align="center">

# 📄 DocuMind AI

### Intelligent Document Processing Platform

**Upload · Extract · Analyze · Export**

A modular PDF processing application built with Python, FastAPI and Streamlit.

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?style=for-the-badge&logo=streamlit)
![Status](https://img.shields.io/badge/Status-Work_in_Progress-orange?style=for-the-badge)

[Features](#-features) • [Architecture](#-architecture) • [Installation](#-run-locally) • [Deployment](#-deploy-to-render) • [Roadmap](#-development-roadmap)

</div>

---

## 📌 Overview

**DocuMind AI** is an intelligent document-processing workspace designed to simplify PDF text extraction and document management.

The application uses FastAPI as its backend and Streamlit as its interactive frontend. Users can upload PDF documents, extract embedded text, review content page by page, and download the extracted results.

The project is being developed toward a more advanced AI-powered document intelligence platform with OCR, LLM-based summarization and structured information extraction.

## 🖥️ Application Features

### 1. Dashboard
- Monitor documents processed.
- Track pages processed.
- View extracted character counts.
- Identify pages flagged for OCR review.

### 2. PDF Extraction
- Upload PDF documents.
- Validate uploaded files.
- Extract embedded PDF text using PyMuPDF.
- Display extraction results and document statistics.

### 3. Document Viewer
- View extracted text page by page.
- Expand individual page sections.
- Copy extracted text.
- Download extracted text.

### 4. Document History
- Search documents by filename.
- Filter extraction status.
- Review previously processed documents.
- Download TXT and JSON results.
- Maintain up to 25 recent documents in the current Streamlit session.

### 5. FastAPI Backend
- REST API for document extraction.
- PDF file validation.
- Structured JSON responses.
- Error handling for invalid and unsupported documents.

## 🏗️ Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend]
    B --> C[API Client]
    C --> D[FastAPI Backend]
    D --> E[PDF Validation]
    E --> F[PyMuPDF Extraction]
    F --> G[Page-wise Text Processing]
    G --> H[JSON Response]
    H --> I[Streamlit Results]
    I --> J[TXT Export]
    I --> K[JSON Export]
```

### Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| FastAPI | Backend REST API |
| Streamlit | Interactive frontend |
| PyMuPDF | PDF text extraction |
| Pydantic | Data validation |
| HTTPX | API communication |
| Pandas | Dashboard data processing |
| Uvicorn | ASGI server |
| Pytest | Automated testing |
| Render | Cloud deployment |

## 📂 Project Structure

```text
documind-ai/
│
├── app/
│   ├── config.py
│   ├── main.py
│   ├── schemas.py
│   └── services/
│       └── pdf_extractor.py
│
├── app_pages/
│   ├── dashboard.py
│   ├── extract.py
│   └── history.py
│
├── ui/
│   ├── api_client.py
│   └── document_utils.py
│
├── tests/
│   ├── test_api.py
│   └── test_frontend.py
│
├── .streamlit/
│   └── config.toml
│
├── streamlit_app.py
├── requirements.txt
├── pytest.ini
├── render.yaml
├── .python-version
├── .gitignore
└── README.md
```

## ⚙️ Run Locally

### Prerequisites

- Python 3.11 or newer.
- Git.
- Visual Studio Code (recommended).

### Step 1: Clone the repository

```bash
git clone https://github.com/polugarimanohar-ai/documind-ai.git
cd documind-ai
```

### Step 2: Create a virtual environment

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
```

### Step 3: Install dependencies

```powershell
.venv\Scripts\python.exe -m pip install --upgrade pip

.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Step 4: Start the FastAPI backend

Open the first terminal:

```powershell
.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Backend URL:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### Step 5: Start the Streamlit frontend

Open a second terminal:

```powershell
.venv\Scripts\python.exe -m streamlit run streamlit_app.py
```

Open the application:

**http://localhost:8501**

If the API runs at a different address, configure `DOCUMIND_API_URL` before starting Streamlit.

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API documentation redirect |
| GET | `/health` | Backend health check |
| POST | `/api/extract` | Upload PDF and extract text |

### Example API request

```bash
curl -X POST "http://127.0.0.1:8000/api/extract" \
-F "file=@sample.pdf"
```

The extraction endpoint returns structured JSON containing document information and page-wise extracted text.

## 📊 Processing Limits

| Parameter | Current limit |
|---|---|
| Maximum PDF upload size | 10 MB |
| Maximum PDF pages | 50 |
| OCR review threshold | Fewer than 20 extracted characters per page |
| Session document history | 25 documents |

**Note:** Pages flagged for OCR review are identified using extracted-text length. The application does not currently perform OCR.

## 🧪 Testing

Run the automated test suite:

```powershell
.venv\Scripts\python.exe -m pytest -v
```

The repository includes tests for:

- API health checks.
- PDF upload and extraction.
- Invalid and corrupted PDF handling.
- Empty and oversized file validation.
- Password-protected PDFs.
- Maximum page-count validation.
- Frontend rendering.
- API-client error handling.

## ☁️ Deploy to Render

The repository includes a `render.yaml` configuration defining two separate services:

| Service | Technology |
|---|---|
| Backend | FastAPI |
| Frontend | Streamlit |

### Deployment instructions

1. Push your project to GitHub.
2. Sign in to [Render](https://render.com/).
3. Create a new Blueprint.
4. Connect your GitHub repository.
5. Deploy the services defined in `render.yaml`.
6. Copy the public HTTPS URL of the backend.
7. Set `DOCUMIND_API_URL` in the frontend service's Environment settings.
8. Redeploy the frontend.
9. Test PDF extraction through the deployed application.

**Deployment information:**

- Region: Singapore.
- Plan: Render Free.
- Services: Separate frontend and backend.
- Free services may spin down after 15 minutes without traffic and take approximately a minute to wake.

These services are intended for demonstration and development, not production workloads.

## 💾 Data Storage and Privacy

Document history and extracted text are currently maintained in the active Streamlit session.

- No persistent database is currently implemented.
- History is limited to 25 recent documents per session.
- Data is not shared between separate sessions.
- History is not preserved after the session ends or the service restarts.

Do not upload confidential documents to a public deployment without reviewing its security and data-handling arrangements.

---

## 🚀 Development Roadmap

DocuMind AI is actively being developed.

### Completed

- [x] PDF upload and validation.
- [x] Embedded PDF text extraction.
- [x] FastAPI backend.
- [x] Streamlit dashboard.
- [x] Document extraction interface.
- [x] Page-wise text viewer.
- [x] TXT and JSON exports.
- [x] Session-based document history.
- [x] API and frontend tests.
- [x] Render deployment configuration.

### Upcoming Features

- [ ] OCR for scanned PDFs and images using PaddleOCR.
- [ ] Groq LLM integration.
- [ ] AI-powered document summarization.
- [ ] Automatic document classification.
- [ ] Structured information extraction.
- [ ] Pydantic-based AI output validation.
- [ ] Extraction quality and confidence indicators.
- [ ] Persistent document history using SQLite.
- [ ] PDF report generation.
- [ ] Docker containerization.

## 🤝 Contributing

Suggestions, improvements and contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Add appropriate tests.
5. Submit a pull request.

## 👨‍💻 Author

<div align="center">

### Polugari Manohar

**AI/ML Engineer | Generative AI | Agentic AI | Python Developer**

[![GitHub](https://img.shields.io/badge/GitHub-Profile-181717?style=for-the-badge&logo=github)](https://github.com/polugarimanohar-ai)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/polugari-manohar-2995a328b/)

[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-6C63FF?style=for-the-badge)](https://polugarimanohar-ai.github.io/)

</div>

## 📄 License

A license has not yet been selected for this project. Add a `LICENSE` file before distributing the repository as open-source software.

---

<div align="center">

**DocuMind AI**

*Making document processing smarter, simpler and more accessible.*

⭐ If you find this project interesting, consider starring the repository.

</div>
