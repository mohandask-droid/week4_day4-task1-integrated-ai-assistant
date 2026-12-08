from fastapi import FastAPI
from app.routers import documents

app = FastAPI(title="Integrated AI Assistant")
app.include_router(documents.router)


@app.get("/")
def health():
    return {"status": "ok"}