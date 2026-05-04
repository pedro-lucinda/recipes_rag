from typing import List
from langchain_core.documents import Document

from app.indexing.embedder import Embedder
from app.indexing.chroma_store import ChromaStore

class Indexer:
    def __init__(self, embedder: Embedder, store: ChromaStore):
        self.embedder = embedder
        self.store = store

    def index_documents(self, docs: List[Document], batch_size: int = 100):
        """
        Index documents into the Chroma store.
        Args:
            docs: List[Document] - The documents to index.
            batch_size: int - The batch size to use for indexing.
        Example:
            indexer = Indexer(embedder=Embedder(), store=ChromaStore())
            indexer.index_documents(docs=[Document(page_content="Hello, world!", metadata={"name": "Hello, world!"}), Document(page_content="Hello, world!", metadata={"name": "Hello, world!"})], batch_size=100)
        """
        for i in range(0, len(docs), batch_size):
            # get a batch of documents
            batch_docs = docs[i:i + batch_size]

            # get the texts, metadatas and ids for the batch
            texts = [doc.page_content for doc in batch_docs]
            metadatas = [doc.metadata for doc in batch_docs]
            ids = [str(i + j) for j in range(len(batch_docs))]

            # embed the texts
            embeddings = self.embedder.embed(texts)

            # add the documents to the store
            self.store.add_documents(
                texts=texts,
                metadata=metadatas,
                embeddings=embeddings,
                ids=ids,
            )