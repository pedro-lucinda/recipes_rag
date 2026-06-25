from app.ingestion.builder import build_record
from app.ingestion.loader import load_recipes
from langchain_core.documents import Document


"""
Ingest recipes into a list of documents.
Example:
    run_ingestion_pipeline(limit=10) -> [Document(page_content="Recipe: Chicken Fried Rice\nDescription: A delicious fried rice with chicken\nTags: Chicken, Rice", metadata={"ingredients": ["chicken", "rice"], "tags": ["chicken", "rice"], "name": "chicken fried rice", "ingredients_raw": ["Chicken", "Rice"], "steps": ["step1", "step2"], "servings": 0, "serving_size": ""}), Document(page_content="Recipe: Chicken Fried Rice\nDescription: A delicious fried rice with chicken\nTags: Chicken, Rice", metadata={"ingredients": ["chicken", "rice"], "tags": ["chicken", "rice"], "name": "chicken fried rice", "ingredients_raw": ["Chicken", "Rice"], "steps": ["step1", "step2"], "servings": 0, "serving_size": ""})]
"""
def run_ingestion_pipeline(limit: int | None = None) -> list[tuple[str, dict]]:
    df = load_recipes()
    if limit is not None:
        df = df.head(limit)
    
    documents = []

    for _, row in df.iterrows():
        try:
            content, metadata = build_record(row)

            doc = Document(
                page_content=content,
                metadata=metadata,
            )

            documents.append(doc)
        except Exception as e:
            print(f"Skipping row due to error: {e}")
            continue

    return documents
