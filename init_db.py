"""Database initialization script for AURA system"""
import sys
import os
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent / "backend"))

from app.config import settings
from app.database import init_db
from app.database.utils import create_database, test_connection


def main():
    """Initialize the database and create all tables"""
    print("\n" + "="*60)
    print("AURA Database Initialization")
    print("="*60)
    
    try:
        # Test connection
        print("\n[1/3] Testing database connection...")
        test_connection()
        print("✓ Connection successful")
        
        # Create database (PostgreSQL only)
        print("\n[2/3] Ensuring database exists...")
        if "sqlite" in settings.get_database_url.lower():
            print("✓ Using SQLite - no database creation needed")
        else:
            create_database()
            print("✓ Database created or already exists")
        
        # Initialize tables
        print("\n[3/3] Creating tables...")
        init_db()
        print("✓ All tables created successfully")
        
        print("\n" + "="*60)
        print("✓ Database initialization complete!")
        print("="*60)
        print(f"\nDatabase URL: {settings.get_database_url}")
        print("\nYou can now start the application with:")
        print("  python -m uvicorn backend.app.main:app --reload")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n✗ Error during initialization: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
