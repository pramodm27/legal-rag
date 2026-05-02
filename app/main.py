from fastapi import FastAPI
from app.models import QueryRequest, QueryResponse
from app.rag_pipeline import LegalRAG

app = FastAPI(title="Legal RAG API")

rag = LegalRAG()

@app.get("/")
def health():
    return {"status": "ok"}

@app.post("/query", response_model=QueryResponse)
def query_rag(request: QueryRequest):
    result = rag.query(request.query)

    return QueryResponse(
        answer=result["answer"],
        sources=result["sources"]
    )
