from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional, List
from app.indexing.embedder import Embedder
from app.indexing.chroma_store import ChromaStore
from app.retrieval.vector_search import VectorSearch
from app.retrieval.pipeline import RetrievalPipeline
from app.ranking.reranker import Reranker
from app.services.recipe_service import RecipeService
from app.handlers.recipe_handler import RecipeHandler
from app.indexing.pipeline import run_indexing_pipeline

app = FastAPI()

class RecipeRequest(BaseModel):
    ingredients: Optional[List[str]] = []
    preferences: Optional[List[str]] = []
    query: Optional[str] = ""

@app.post("/recipes")
def get_recipes(request: RecipeRequest):
    user_input = request.model_dump()
    
    embedder = Embedder()
    store = ChromaStore()

    vector_search = VectorSearch(embedder, store)
    retrieval_pipeline = RetrievalPipeline(vector_search)
    reranker = Reranker(top_k=5)

    recipe_service = RecipeService(retrieval_pipeline, reranker)
    handler = RecipeHandler(recipe_service)

    result = handler.handle(user_input)

    return result

@app.get("/ingest")
def ingest(limit: int | None = None):
    n_docs = run_indexing_pipeline(limit=limit)
    store = ChromaStore()
    return {
        "status": "success",
        "documents_processed": n_docs,
        "limit": limit,
        "collection_count": store.count(),
    }