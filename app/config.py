from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

_REPO_ROOT = Path(__file__).resolve().parents[1]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=_REPO_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    chroma_host: str = "localhost"
    chroma_port: int = 8000

    # LangChain OpenAIEmbeddings (LlamaIndex uses these via LangchainEmbedding).
    openai_api_key: str | None = Field(default=None, description="Optional; OpenAI also reads OPENAI_API_KEY")
    openai_embedding_model: str = "text-embedding-3-small"


settings = Settings()
