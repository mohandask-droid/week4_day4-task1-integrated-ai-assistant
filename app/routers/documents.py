from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.parser import extract_pdf, extract_docx
from app.services.chunker import chunk_text
from app.services import store

router = APIRouter(prefix="/documents", tags=["documents"])

ALLOWED = {".pdf": extract_pdf, ".docx": extract_docx}


@router.post("", status_code=201)
async def upload_document(file: UploadFile = File(...)):
    ext = Path(file.filename or "").suffix.lower()
    if ext not in ALLOWED:
        raise HTTPException(status_code=415, detail="Only PDF and .docx files are supported")

    data = await file.read()
    try:
        text = ALLOWED[ext](data)
    except Exception:
        raise HTTPException(status_code=400, detail="Could not read the file")

    if not text.strip():
        raise HTTPException(status_code=422, detail="No extractable text in the file")

    chunks = chunk_text(text)
    doc_id = store.next_id()
    store.add_document(doc_id, file.filename, chunks)
    return {"id": doc_id, "chunks": len(chunks)}


@router.get("")
def get_documents():
    return store.list_documents()