"""Database models using SQLAlchemy ORM"""
from sqlalchemy import Column, Integer, String, Text, DateTime, Float, Boolean, ForeignKey, LargeBinary
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
import json

Base = declarative_base()


class User(Base):
    """Database model for storing user information"""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True)
    email = Column(String(100), unique=True, index=True)
    full_name = Column(String(100), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    conversations = relationship("Conversation", back_populates="user", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}', email='{self.email}')>"


class Conversation(Base):
    """Database model for storing conversations"""

    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), index=True)
    title = Column(String(200), nullable=True)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="conversations")
    messages = relationship("Message", back_populates="conversation", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Conversation(id={self.id}, user_id={self.user_id}, title='{self.title}')>"


class Message(Base):
    """Database model for storing chat messages"""

    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    conversation_id = Column(Integer, ForeignKey("conversations.id", ondelete="CASCADE"), index=True)
    user_message = Column(Text, nullable=False)
    bot_response = Column(Text, nullable=True)
    context_relevance = Column(Float, nullable=True)
    tokens_used = Column(Integer, nullable=True)
    response_time_ms = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    conversation = relationship("Conversation", back_populates="messages")
    embedding = relationship("Embedding", back_populates="message", uselist=False, cascade="all, delete-orphan")
    documents = relationship("Document", secondary="message_documents", back_populates="messages")

    def __repr__(self):
        return f"<Message(id={self.id}, conversation_id={self.conversation_id})>"


class Embedding(Base):
    """Database model for storing message embeddings for semantic search"""

    __tablename__ = "embeddings"

    id = Column(Integer, primary_key=True, index=True)
    message_id = Column(Integer, ForeignKey("messages.id", ondelete="CASCADE"), index=True, unique=True)
    embedding_type = Column(String(50), default="sentence-transformer")  # Type of embedding model used
    model_name = Column(String(100), default="all-MiniLM-L6-v2")  # Name of embedding model
    embedding_vector = Column(LargeBinary, nullable=False)  # Serialized numpy array or list
    embedding_dimension = Column(Integer, default=384)  # Dimension of embedding vector
    text_content = Column(Text, nullable=True)  # Optional: stored text for reference
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    message = relationship("Message", back_populates="embedding")

    def __repr__(self):
        return f"<Embedding(id={self.id}, message_id={self.message_id}, dimension={self.embedding_dimension})>"


class Document(Base):
    """Database model for storing documents for RAG (Retrieval Augmented Generation)"""

    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    chunk_index = Column(Integer, default=0)
    source = Column(String(500), nullable=True)  # URL or file path
    source_type = Column(String(50), nullable=True)  # pdf, web, text, etc.
    embedding_id = Column(String(100), nullable=True)  # Reference to external vector store
    tokens = Column(Integer, nullable=True)  # Number of tokens in document
    doc_metadata = Column(Text, nullable=True)  # JSON metadata
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    messages = relationship("Message", secondary="message_documents", back_populates="documents")

    def __repr__(self):
        return f"<Document(id={self.id}, title='{self.title}', source='{self.source}')>"


class MessageDocument(Base):
    """Association table for many-to-many relationship between Messages and Documents"""

    __tablename__ = "message_documents"

    message_id = Column(Integer, ForeignKey("messages.id", ondelete="CASCADE"), primary_key=True, index=True)
    document_id = Column(Integer, ForeignKey("documents.id", ondelete="CASCADE"), primary_key=True, index=True)
    relevance_score = Column(Float, nullable=True)  # How relevant this document was to the message
    created_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<MessageDocument(message_id={self.message_id}, document_id={self.document_id})>"
