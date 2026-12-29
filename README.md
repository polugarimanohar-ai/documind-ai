# DocuMind AI

Intelligent document processing with FastAPI. **Work in progress.**

## Status
- [x] PDF upload, validation and text extraction
- [x] Streamlit dashboard, extraction UI and session history
- [ ] OCR for scanned PDFs and images
- [ ] AI structured extraction and summaries (Groq)
- [ ] Validation and confidence indicators
- [ ] Persistent document history and PDF export
- [ ] Docker

## Run locally

Use Python 3.11 or newer. In PowerShell, install dependencies once from the
project directory:

    py -3.12 -m venv .venv
    .venv\Scripts\python.exe -m pip install -r requirements.txt

Start the FastAPI backend in one terminal:

    .venv\Scripts\python.exe -m uvicorn app.main:app --reload

Start the Streamlit frontend in a second terminal:

    .venv\Scripts\python.exe -m streamlit run streamlit_app.py

The dashboard opens at http://localhost:8501. The API docs remain at
http://127.0.0.1:8000/docs. Set `DOCUMIND_API_URL` if the API is running at a
different address.

Document history and extracted text are held in the current Streamlit session
only; they are not saved to a database or shared between sessions. The app
keeps the 25 most recent documents in a session. OCR is not implemented yet.

## Deploy to Render

`render.yaml` defines separate FastAPI and Streamlit web services in Singapore
using Render's free plan. Push this repository to GitHub, then create a
Blueprint in the Render dashboard and connect the repository. When prompted,
set `DOCUMIND_API_URL` on the frontend to the API service's HTTPS URL. If the
API URL is not available yet, set it under the frontend service's Environment
settings after the API deploys, then redeploy the frontend.

Render free web services spin down after 15 minutes without traffic and can take
about a minute to wake. They are intended for demos, not production. This app
does not persist document history between sessions or service restarts.

## Test
    .venv\Scripts\python.exe -m pytest -v
