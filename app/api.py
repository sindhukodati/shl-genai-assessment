from fastapi import APIRouter
from app.schemas import QueryRequest
from app.embeddings import load_vector_store
from app.rag import rag_recommend

router = APIRouter()

index, df = load_vector_store()

@router.get("/health")
def health():
    return {"status": "healthy"}

@router.post("/recommend")
def recommend(req: QueryRequest):
    results = rag_recommend(req.query, index, df)
    return {"recommended_assessments": results}
