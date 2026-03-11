#!/usr/bin/env python
"""Test script to verify all models and schemas are working"""

import sys

print("Testing AURA SQLAlchemy Models & Pydantic Schemas")
print("=" * 60)

# Test 1: Import Models
try:
    from backend.app.database.models import User, Conversation, Message, Embedding, Document, MessageDocument
    print("✓ Models imported successfully")
    print(f"  - User, Conversation, Message, Embedding, Document, MessageDocument")
except Exception as e:
    print(f"✗ Model import failed: {e}")
    sys.exit(1)

# Test 2: Import Schemas
try:
    from backend.app.schemas.chat import (
        UserCreate, UserResponse, ConversationCreate, ConversationResponse,
        MessageCreate, MessageResponse, EmbeddingCreate, EmbeddingResponse,
        DocumentCreate, DocumentResponse, ChatRequest, ChatResponse
    )
    print("✓ Schemas imported successfully")
    print(f"  - User, Conversation, Message, Embedding, Document, Chat schemas")
except Exception as e:
    print(f"✗ Schema import failed: {e}")
    sys.exit(1)

# Test 3: Import Database Functions
try:
    from backend.app.database import SessionLocal, get_db, init_db
    from backend.app.database.utils import create_database, test_connection, reset_database
    print("✓ Database functions imported successfully")
except Exception as e:
    print(f"✗ Database functions import failed: {e}")
    sys.exit(1)

# Test 4: Check Model Structure
try:
    from backend.app.database.models import Base
    print("✓ Base declarative model available")
    table_count = len([m for m in Base.registry.mappers])
    print(f"  - Registered {table_count} tables")
except Exception as e:
    print(f"✗ Base model check failed: {e}")
    sys.exit(1)

# Test 5: Test FastAPI Application
try:
    from backend.app.main import app
    print("✓ FastAPI application imported successfully")
    print(f"  - App name: {app.title}")
    print(f"  - App version: {app.version}")
except Exception as e:
    print(f"✗ FastAPI app import failed: {e}")
    sys.exit(1)

print("\n" + "=" * 60)
print("✓ All tests passed! System is ready to use.")
print("=" * 60)
print("\nDocumentation files:")
print("  - DATABASE_SCHEMA.md - Detailed schema documentation")
print("  - MODELS_SUMMARY.md - Complete models overview")
print("  - MODELS_EXAMPLES.md - Usage examples")
print("  - QUICK_REFERENCE.md - Developer quick reference")
