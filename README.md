# Aura AI Chatbot Backend

Professional FastAPI backend for an AI-powered chatbot with embeddings, RAG capabilities, and database integration.

## Project Structure

```
backend/
├── app/
│   ├── __init__.py                 # Application package
│   ├── main.py                     # FastAPI application entry point
│   ├── config.py                   # Configuration and settings
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes/
│   │       ├── __init__.py
│   │       └── chat.py             # Chat endpoints
│   ├── services/
│   │   ├── __init__.py
│   │   ├── chat_service.py         # Chat business logic
│   │   └── embeddings_service.py   # Embeddings generation
│   ├── preprocessing/
│   │   ├── __init__.py
│   │   └── text_processor.py       # Text preprocessing utilities
│   ├── database/
│   │   ├── __init__.py
│   │   ├── models.py               # SQLAlchemy ORM models
│   │   └── db.py                   # Database connection/session
│   ├── embeddings/
│   │   ├── __init__.py
│   │   └── embeddings.py           # Vector store management
│   └── schemas/
│       ├── __init__.py
│       └── chat.py                 # Pydantic request/response schemas
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
└── README.md                       # This file
```

## Modules Overview

### API Routes (`app/api/routes/`)
- **chat.py**: Defines endpoints for chat interactions
  - `POST /api/chat/message` - Send message to chatbot
  - `GET /api/chat/history` - Retrieve conversation history
  - `DELETE /api/chat/history` - Clear conversation history

### Services (`app/services/`)
- **chat_service.py**: Core business logic for processing messages and generating responses
- **embeddings_service.py**: Handles embedding generation using sentence transformers

### Preprocessing (`app/preprocessing/`)
- **text_processor.py**: Text cleaning, tokenization, chunking, and preprocessing utilities

### Database (`app/database/`)
Comprehensive database models for a conversational AI system:

- **models.py**: SQLAlchemy ORM models:
  - `User` - User account information
  - `Conversation` - Conversation sessions linked to users
  - `Message` - Chat messages within conversations
  - `Embedding` - Semantic embeddings for messages (for similarity search)
  - `Document` - Documents for RAG (Retrieval Augmented Generation)
  - `MessageDocument` - Junction table for message-document relationships

- **db.py**: Database connection and session management
  - Automatic connection pooling for PostgreSQL
  - UTC timezone configuration
  - SQLite support (development)
  - PostgreSQL support (production with optimized pooling)
  - Connection health checks (pool_pre_ping)

- **utils.py**: Database utility functions
  - `create_database()` - Create PostgreSQL database
  - `drop_database()` - Drop database
  - `test_connection()` - Verify database connection
  - `reset_database()` - Drop and recreate all tables

**Key Features:**
- One-to-many relationships: User → Conversations → Messages
- One-to-one relationship: Message → Embedding
- Many-to-many relationship: Messages ↔ Documents
- Cascading deletes for referential integrity
- Soft deletes with `is_active` flags
- Full audit trail (created_at, updated_at timestamps)

See [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md) for detailed schema documentation.

### Embeddings (`app/embeddings/`)
- **embeddings.py**: Vector store implementation (extensible for FAISS, Pinecone, etc.)

### Schemas (`app/schemas/`)
Comprehensive Pydantic models for request/response validation and data serialization:

**User Schemas:**
- `UserCreate` - Create new user (username, email, full_name)
- `UserUpdate` - Update user information
- `UserResponse` - User response with id, timestamps, and status

**Conversation Schemas:**
- `ConversationCreate` - Create new conversation
- `ConversationUpdate` - Update conversation title/description
- `ConversationResponse` - Full conversation details
- `ConversationWithMessages` - Conversation with all its messages

**Message Schemas:**
- `MessageCreate` - Create message with conversation_id
- `MessageResponse` - Message with bot response and metadata
- `MessageWithEmbeddingResponse` - Message with embedding details

**Embedding Schemas:**
- `EmbeddingCreate` - Store embedding vector for a message
- `EmbeddingResponse` - Embedding details with model info

**Document Schemas:**
- `DocumentCreate` - Create document with content and metadata
- `DocumentResponse` - Document details

**Chat Interaction Schemas:**
- `ChatRequest` - User message with context options
- `ChatResponse` - Bot response with sources and metadata

**Query Schemas:**
- `MessageHistory` - Historical message retrieval

All schemas use Pydantic v2 with `ConfigDict(from_attributes=True)` for ORM conversion.

## Getting Started

### Installation

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Initialize the database:
```bash
# Automated initialization that creates database and tables
python init_db.py

# This will:
# - Create PostgreSQL database (if using PostgreSQL)
# - Test database connection
# - Create all tables from models
```

### Running the Application

```bash
# Development mode (with auto-reload)
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Production mode
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### API Documentation

- **Interactive Docs (Swagger UI)**: `http://localhost:8000/docs`
- **Alternative Docs (ReDoc)**: `http://localhost:8000/redoc`
- **OpenAPI Schema**: `http://localhost:8000/openapi.json`

## Configuration

All configuration is managed through environment variables in `.env`.

### Database Configuration

The application supports both **SQLite** (development) and **PostgreSQL** (production):

#### Option 1: PostgreSQL (Recommended for Production)
```env
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=your_secure_password
DB_NAME=aura_chatbot
```

#### Option 2: Direct Database URL Override
```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/aura_chatbot
DATABASE_URL=sqlite:///./chatbot.db
```

#### Database Initialization
Run the initialization script to create the database and tables:
```bash
python init_db.py
```

This script will:
- Create the PostgreSQL database (if using PostgreSQL)
- Test the database connection
- Create all required tables

### Application Configuration

- `EMBEDDING_MODEL`: Sentence transformer model for embeddings (default: `sentence-transformers/all-MiniLM-L6-v2`)
- `LLM_MODEL`: LLM model to use (e.g., `gpt-3.5-turbo`)
- `LLM_API_KEY`: API key for LLM provider
- `VECTOR_STORE_TYPE`: Vector store implementation (`faiss`, `pinecone`, `weaviate`)
- `ECHO_SQL`: Enable SQLAlchemy SQL echo for debugging (default: `False`)

### Database Utilities

Use the database utilities for common operations:

```python
from app.database.utils import create_database, test_connection, reset_database

# Create database
create_database()

# Test connection
test_connection()

# Reset all tables
reset_database()
```

## Data Models & Relationships

The system uses a relational model that supports multi-user conversations with semantic search capabilities:

### User → Conversations → Messages → Embeddings

```
User (1)
  ├─ Conversation (N) [user_id FK]
     ├─ Message (N) [conversation_id FK]
     │  ├─ Embedding (1) [message_id FK]
     │  └─ Documents (N) [via MessageDocument junction]
     └─ Document (N) [for RAG context]
```

### Key Features:
- **Cascading Deletes**: User deletion cascades to conversations → messages → embeddings
- **Soft Deletes**: `is_active` flag for user and conversation archival
- **Embeddings**: LargeBinary storage for semantic search vectors
- **RAG Context**: Messages linked to source documents for retrieval
- **Audit Trail**: `created_at` and `updated_at` timestamps on all entities

For detailed schema documentation, see [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md)

## Development

### Code Quality

```bash
# Format code
black app/

# Lint
flake8 app/

# Type checking
mypy app/
```

### Testing

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=app
```

## Database Migrations

Using Alembic for schema management:

```bash
# Create migration
alembic revision --autogenerate -m "Description"

# Apply migration
alembic upgrade head

# Rollback
alembic downgrade -1
```

## Key Implementation TODOs

- [ ] Implement LLM integration (OpenAI, Hugging Face, etc.)
- [ ] Implement RAG pipeline with vector store
- [ ] Complete embeddings similarity search
- [ ] Implement message storage and retrieval
- [ ] Add authentication and authorization
- [ ] Add rate limiting and caching
- [ ] Implement logging and monitoring
- [ ] Add data validation and error handling
- [ ] Create comprehensive test suite
- [ ] Set up CI/CD pipeline

## Dependencies

### Core
- **FastAPI**: Modern web framework for building APIs
- **Uvicorn**: ASGI server
- **Pydantic**: Data validation using Python type hints
- **SQLAlchemy**: ORM for database interactions

### ML/Embeddings
- **Sentence Transformers**: Generate semantic embeddings
- **NumPy**: Numerical computing
- **Scikit-learn**: Machine learning utilities

### Optional Vector Stores
- **FAISS**: Efficient similarity search (CPU/GPU)
- **Pinecone**: Managed vector database
- **Weaviate**: Vector search engine

## Security Considerations

- Update `SECRET_KEY` in `.env` for production
- Use environment variables for sensitive data
- Implement proper authentication and authorization
- Validate all user inputs
- Use HTTPS in production
- Implement rate limiting
- Regular security audits

## Performance Tips

- Use embeddings caching for frequently used documents
- Implement async operations for I/O-bound tasks
- Use connection pooling for database queries
- Batch embedding generation for multiple texts
- Consider using Redis for caching

## License

[Add your license information]

## Contributing

[Add contribution guidelines]

## Support

[Add support information]
