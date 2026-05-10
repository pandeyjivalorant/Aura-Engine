from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    app_name: str = "AuraSearch"
    version: str = "1.0.0"
    log_level: str = "INFO"

    # Ollama
    ollama_base_url: str = "http://localhost:11434"
    llm_model: str = "llama3.2:3b"

    # ChromaDB
    chroma_host: str = "localhost"
    chroma_port: int = 8000
    collection_name: str = "aura_products"

    # Embedding
    embedding_model: str = "all-MiniLM-L6-v2"

    model_config = {"env_prefix": "AURA_", "case_sensitive": False}


@lru_cache()
def get_settings() -> Settings:
    return Settings()
