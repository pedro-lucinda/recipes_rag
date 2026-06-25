# recipes-rag

Recipe search API that ingests a CSV of recipes, embeds them with OpenAI, stores vectors in [Chroma](https://www.trychroma.com/), and returns ranked suggestions from natural language plus optional ingredient and preference hints.

## Requirements

- **Python** 3.14+ (see `.python-version`)
- **[uv](https://docs.astral.sh/uv/)** (recommended) or another PEP 517 installer
- **OpenAI API key** for embeddings (`text-embedding-3-small` by default)

## Setup

```bash
cd recipes_rag
uv sync
```

Set your API key (either is fine):

```bash
export OPENAI_API_KEY="sk-..."
```

Optional: create a `.env` in the project root. `app/config.py` loads it and supports:

| Variable | Default | Purpose |
|----------|---------|---------|
| `OPENAI_API_KEY` | — | Embeddings (also read by the OpenAI client from the environment) |
| `OPENAI_EMBEDDING_MODEL` | `text-embedding-3-small` | Embedding model name |

Chroma persists to `./chroma_db` relative to the process working directory. Run commands from the repo root so the index path stays consistent.

## Run the API

```bash
uv run fastapi dev main.py
```

- Interactive docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- OpenAPI JSON: [http://127.0.0.1:8000/openapi.json](http://127.0.0.1:8000/openapi.json)

## Usage flow

1. **Index the dataset** (one-time or when you change the CSV). This reads `app/data/raw/recipes_ingredients.csv`, normalizes rows, embeds in batches, and writes to Chroma. Full runs can take a long time and consume API quota.

   ```http
   GET /ingest
   GET /ingest?limit=100
   ```

   Omit `limit` to index the full CSV. Pass `limit` to cap how many recipes are embedded (useful for local testing).

   Response includes `documents_processed` and `collection_count`.

2. **Search for recipes**

   ```http
   POST /recipes
   Content-Type: application/json

   {
     "ingredients": ["chicken", "rice"],
     "preferences": ["quick"],
     "query": "easy weeknight dinner"
   }
   ```

   All fields are optional. If the index is empty, the handler returns `status: "no_index"` and tells you to call `/ingest` first.

## How it works (short)

- **Ingestion** (`app/ingestion/`): CSV → normalized records → LangChain `Document` objects.
- **Indexing** (`app/indexing/`): OpenAI embeddings → Chroma collection `recipes`.
- **Retrieval** (`app/retrieval/`): Build a query string from the request → vector search for candidates.
- **Ranking** (`app/ranking/`): Ingredient overlap and other signals → rerank to top *k* (default 5).
- **HTTP** (`main.py`, `app/handlers/`, `app/services/`): Wires the pipeline for `/ingest` and `/recipes`.


## Project layout

| Path | Role |
|------|------|
| `main.py` | FastAPI app and routes |
| `app/data/raw/` | Source CSV |
| `app/ingestion/` | Load and normalize recipes |
| `app/indexing/` | Embed and upsert into Chroma |
| `app/retrieval/` | Query construction and vector search |
| `app/ranking/` | Scoring and reranking |
| `app/services/` | Orchestrates retrieval + rerank |
| `app/handlers/` | Response shaping and empty-index messages |
