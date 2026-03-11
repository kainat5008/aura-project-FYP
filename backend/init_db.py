#!/usr/bin/env python
"""Database initialization script for AURA backend"""

import sys
from app.database.db import init_db, engine
from app.database.utils import create_database, test_connection, reset_database
from app.config import settings


def main():
    """Main initialization function"""
    print("=" * 60)
    print("AURA Database Initialization")
    print("=" * 60)
    print(f"\nDatabase URL: {settings.get_database_url}")
    print(f"Database Type: {'PostgreSQL' if 'postgresql' in settings.get_database_url else 'SQLite'}")
    
    # Step 1: Create database (PostgreSQL only)
    if "postgresql" in settings.get_database_url:
        print("\n1. Creating PostgreSQL database...")
        if not create_database():
            print("ERROR: Failed to create database!")
            sys.exit(1)
        print("✓ Database ready")
    
    # Step 2: Test connection
    print("\n2. Testing database connection...")
    if not test_connection():
        print("ERROR: Failed to connect to database!")
        sys.exit(1)
    print("✓ Connection successful")
    
    # Step 3: Create tables
    print("\n3. Creating database tables...")
    try:
        init_db()
        print("✓ Tables created successfully")
    except Exception as e:
        print(f"ERROR: Failed to create tables: {e}")
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("Database initialization complete!")
    print("=" * 60)
    print("\nYou can now run the application:")
    print("  python -m uvicorn app.main:app --reload")
    print()


if __name__ == "__main__":
    main()
