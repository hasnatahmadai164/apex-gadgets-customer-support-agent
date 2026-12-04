from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    database_url: str

    reference_document_path: str

    pinecone_api_key: str
    pinecone_index_name: str

    openai_api_key: str
    openai_model_router: str = "gpt-4o-mini"
    openai_model_rag: str = "gpt-4o-mini"
    openai_model_orders_tickets: str = "gpt-4o-mini"
    openai_embedding_model: str = "text-embedding-3-small"

    gmail_client_id: str
    gmail_client_secret: str
    gmail_token_path: str
    gmail_token_json: str | None = None


@lru_cache
def get_settings() -> Settings:
    return Settings()
