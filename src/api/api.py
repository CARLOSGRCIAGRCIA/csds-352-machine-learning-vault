from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from lib.document_processor import DocumentProcessor
from lib.console_manager import console_manager
from config.settings import settings

app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)

processor = DocumentProcessor()


class DocumentRequest(BaseModel):
    directory: str


class QueryRequest(BaseModel):
    query: str
    top_k: int = 5


class DocumentResult(BaseModel):
    id: str
    document: str
    metadata: dict
    distance: float


@app.post("/process-documents/")
async def process_documents(request: DocumentRequest):
    try:
        processor.process_documents(request.directory)
        return {"status": "success", "message": "Documents processed successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/search-similar/")
async def search_similar(request: QueryRequest) -> List[DocumentResult]:
    try:
        results = processor.search_similar(request.query, request.top_k)
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health/")
async def health_check():
    return {"status": "healthy"}
