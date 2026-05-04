import chromadb
from typing import List

class ChromaStore:
    def __init__(self, persist_directory: str = "./chroma_db"):
        self.client = chromadb.PersistentClient(path=persist_directory)
        
        self.collection = self.client.get_or_create_collection(
            name="recipes",
        )

    def count(self) -> int:
        return self.collection.count()

    def add_documents(self, texts: List[str], metadata: List[dict], embeddings: List[List[float]], ids: List[str]) -> List[str]:
        """
        Add documents to the Chroma collection.
        Example:
            chroma_store = ChromaStore()
            chroma_store.add_documents(texts=["Hello, world!", "Hello, world!"], metadata=[{"name": "Hello, world!"}, {"name": "Hello, world!"}], embeddings=[[0.1, 0.2, 0.3], [0.1, 0.2, 0.3]], ids=["1", "2"]) -> ["1", "2"]
        """
        self.collection.add(
            documents=texts,
            metadatas=metadata,
            embeddings=embeddings,
            ids=ids,
        )

    def query(self, query_embedding: List[float], n_results: int = 10) -> List[List[str]]:
        """
        Query the Chroma collection.
        Example:
            chroma_store = ChromaStore()
            chroma_store.query(query_embedding=[[0.1, 0.2, 0.3]], n_results=10) -> [[{"id": "1", "metadata": {"name": "Hello, world!"}}, {"id": "2", "metadata": {"name": "Hello, world!"}}]]
        """
        return self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
        )