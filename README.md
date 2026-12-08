# Integrated AI Assistant

FastAPI backend with RAG over uploaded PDF and Word files.

## Setup
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload

## Endpoints
- POST /documents: upload a .pdf or .docx (415 for other types)
- GET /documents: list uploaded documents