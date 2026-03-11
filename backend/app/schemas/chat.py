"""Pydantic schemas for API request/response validation"""
from pydantic import BaseModel, Field, EmailStr, ConfigDict
from typing import Optional, List
from datetime import datetime


# ============ User Schemas ============

class UserBase(BaseModel):
    """Base user schema"""

    username: str = Field(..., min_length=3, max_length=50, description="Username")
    email: EmailStr = Field(..., description="User email")
    full_name: Optional[str] = Field(None, max_length=100, description="Full name")


class UserCreate(UserBase):
    """Schema for creating a new user"""

    pass


class UserUpdate(BaseModel):
    """Schema for updating user information"""

    full_name: Optional[str] = Field(None, max_length=100)
    is_active: Optional[bool] = None


class UserResponse(UserBase):
    """Schema for user response"""

    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ============ Conversation Schemas ============

class ConversationBase(BaseModel):
    """Base conversation schema"""

    title: Optional[str] = Field(None, max_length=200, description="Conversation title")
    description: Optional[str] = Field(None, description="Conversation description")


class ConversationCreate(ConversationBase):
    """Schema for creating a new conversation"""

    pass


class ConversationUpdate(BaseModel):
    """Schema for updating conversation"""

    title: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None


class ConversationResponse(ConversationBase):
    """Schema for conversation response"""

    id: int
    user_id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ============ Message Schemas ============

class MessageBase(BaseModel):
    """Base message schema"""

    user_message: str = Field(..., min_length=1, max_length=5000, description="User message")


class MessageCreate(MessageBase):
    """Schema for creating a new message"""

    conversation_id: int = Field(..., description="Conversation ID")


class MessageResponse(MessageBase):
    """Schema for message response"""

    id: int
    conversation_id: int
    bot_response: Optional[str] = None
    context_relevance: Optional[float] = Field(None, ge=0, le=1)
    tokens_used: Optional[int] = None
    response_time_ms: Optional[float] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class MessageWithEmbeddingResponse(MessageResponse):
    """Schema for message with embedding data"""

    embedding_id: Optional[int] = None
    embedding_dimension: Optional[int] = None


# ============ Embedding Schemas ============

class EmbeddingBase(BaseModel):
    """Base embedding schema"""

    embedding_type: str = Field(default="sentence-transformer", description="Type of embedding model")
    model_name: str = Field(default="all-MiniLM-L6-v2", description="Name of embedding model")


class EmbeddingCreate(EmbeddingBase):
    """Schema for creating an embedding"""

    message_id: int = Field(..., description="Message ID")
    embedding_vector: List[float] = Field(..., description="Embedding vector")
    embedding_dimension: int = Field(default=384, description="Dimension of embedding")
    text_content: Optional[str] = None


class EmbeddingResponse(EmbeddingBase):
    """Schema for embedding response"""

    id: int
    message_id: int
    embedding_dimension: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ============ Document Schemas ============

class DocumentBase(BaseModel):
    """Base document schema"""

    title: str = Field(..., max_length=200, description="Document title")
    content: str = Field(..., description="Document content")
    source: Optional[str] = Field(None, max_length=500, description="Document source URL or path")
    source_type: Optional[str] = Field(None, max_length=50, description="Type of source (pdf, web, text, etc.)")
    doc_metadata: Optional[dict] = Field(None, description="Additional metadata")


class DocumentCreate(DocumentBase):
    """Schema for creating a document"""

    chunk_index: int = Field(default=0, description="Chunk index for chunked documents")


class DocumentResponse(DocumentBase):
    """Schema for document response"""

    id: int
    chunk_index: int
    tokens: Optional[int] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ============ Chat Interaction Schemas ============

class ChatRequest(BaseModel):
    """Schema for chat message request"""

    message: str = Field(..., min_length=1, max_length=5000, description="User message")
    conversation_id: Optional[int] = Field(None, description="Optional conversation ID")
    include_context: bool = Field(default=True, description="Include context from documents")
    top_k_context: int = Field(default=5, ge=1, le=20, description="Number of context documents to retrieve")

    class Config:
        json_schema_extra = {
            "example": {
                "message": "What is machine learning?",
                "conversation_id": 1,
                "include_context": True,
                "top_k_context": 5,
            }
        }


class ChatResponse(BaseModel):
    """Schema for chat message response"""

    response: str = Field(..., description="Bot response message")
    message_id: int = Field(..., description="Saved message ID")
    confidence: Optional[float] = Field(None, ge=0, le=1, description="Response confidence score")
    sources: Optional[List[DocumentResponse]] = Field(None, description="Source documents used")
    tokens_used: Optional[int] = None
    response_time_ms: Optional[float] = None

    class Config:
        json_schema_extra = {
            "example": {
                "response": "Machine learning is a subset of artificial intelligence...",
                "message_id": 123,
                "confidence": 0.95,
                "tokens_used": 256,
                "response_time_ms": 1250.5,
            }
        }


# ============ Conversation History Schemas ============

class ConversationWithMessages(ConversationResponse):
    """Schema for conversation with all messages"""

    messages: List[MessageResponse] = []


class MessageHistory(MessageResponse):
    """Schema for chat message history"""

    class Config:
        from_attributes = True
