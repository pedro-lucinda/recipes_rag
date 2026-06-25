from app.ingestion.pipeline import run_ingestion_pipeline
from app.indexing.embedder import Embedder
from app.indexing.chroma_store import ChromaStore
from app.indexing.indexer import Indexer

def run_indexing_pipeline(
    limit: int | None = None,
    batch_size: int = 100
):
    docs = run_ingestion_pipeline(limit=limit)

    print(f"Loaded {len(docs)} documents")

    embedder = Embedder()
    store = ChromaStore()
    indexer = Indexer(embedder, store)

    indexer.index_documents(docs, batch_size=batch_size)

    print("Indexing complete.")
    return len(docs)

