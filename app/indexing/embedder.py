from typing import List

from openai import OpenAI

from app.config import settings


class Embedder:
    def __init__(self, model: str | None = None):
        self.client = OpenAI(api_key=settings.openai_api_key)
        self.model = model or settings.openai_embedding_model

    def embed(self, texts: List[str]) -> List[List[float]]:
        """
        embed texts using the OpenAI API.
        """
        response = self.client.embeddings.create(
            model=self.model,
            input=texts,
        )
        return [item.embedding for item in response.data]
    
    def embed_in_batches(self, texts: List[str], batch_size: int = 100):
        """
        embed texts using the OpenAI API in batches.
        Example:
            embedder = Embedder()
            embedder.embed_in_batches(["Hello, world!", "Hello, world!"], batch_size=100) -> [[0.1, 0.2, 0.3], [0.1, 0.2, 0.3]]
        """
        all_embeddings = []

        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]
            all_embeddings.extend(self.embed(batch))

        return all_embeddings