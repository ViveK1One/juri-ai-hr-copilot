from pathlib import Path
from uuid import uuid4

import chromadb
from fastapi import APIRouter, Depends, File, UploadFile
from pypdf import PdfReader

from src.api.deps import require_roles
from src.api.schemas import AskRequest
from src.core.config import settings

router = APIRouter(prefix="/knowledge", tags=["knowledge"])


@router.post("/upload-policy-pdf")
async def upload_policy_pdf(
    file: UploadFile = File(...), _user: dict = Depends(require_roles("admin", "hr"))
) -> dict:
    uploads = Path("uploads")
    uploads.mkdir(parents=True, exist_ok=True)
    file_path = uploads / f"{uuid4()}-{file.filename}"
    file_path.write_bytes(await file.read())

    pdf = PdfReader(str(file_path))
    text = "\n".join(page.extract_text() or "" for page in pdf.pages).strip()

    client = chromadb.HttpClient(host=settings.chroma_host, port=settings.chroma_port)
    collection = client.get_or_create_collection("hr-policies")
    if text:
        collection.add(ids=[str(uuid4())], documents=[text], metadatas=[{"filename": file.filename}])

    return {"status": "indexed", "filename": file.filename, "chars": len(text)}


@router.post("/search")
async def search_knowledge(
    payload: AskRequest, _user: dict = Depends(require_roles("admin", "hr", "employee"))
) -> dict:
    client = chromadb.HttpClient(host=settings.chroma_host, port=settings.chroma_port)
    collection = client.get_or_create_collection("hr-policies")
    results = collection.query(query_texts=[payload.question], n_results=3)
    return {"matches": results.get("documents", [[]])[0]}
