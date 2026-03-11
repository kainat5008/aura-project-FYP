"""Application configuration and settings"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    # API Configuration
    app_name: str = "Aura AI Chatbot"
    app_version: str = "0.1.0"
    debug: bool = False

    # API Server
    host: str = "0.0.0.0"
    port: int = 8000

    # Database Configuration
    # PostgreSQL variables (if not provided, falls back to SQLite)
    db_host: str = "localhost"
    db_port: int = 5432
    db_user: str = "postgres"
    db_password: str = "postgres"
    db_name: str = "aura_chatbot"
    
    # Database URL (can override with direct URL)
    database_url: Optional[str] = None
    echo_sql: bool = False
    
    @property
    def get_database_url(self) -> str:
        """Construct database URL from components or use provided URL"""
        if self.database_url:
            return self.database_url
        # PostgreSQL URL
        return f"postgresql://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"

    # Embeddings Configuration
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    embedding_dimension: int = 384

    # LLM Configuration
    llm_model: str = "gpt-3.5-turbo"
    llm_api_key: Optional[str] = None

    # Vector Store Configuration
    vector_store_type: str = "faiss"  # faiss, pinecone, weaviate, etc.

    # Preprocessing Configuration
    max_text_length: int = 1000
    chunk_size: int = 500
    chunk_overlap: int = 50

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
