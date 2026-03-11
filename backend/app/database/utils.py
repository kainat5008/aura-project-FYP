"""Database utility functions and helpers"""
import os
from typing import Optional
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
from psycopg2 import sql
from ..config import settings


def create_database() -> bool:
    """
    Create PostgreSQL database if it doesn't exist.
    
    Returns:
        bool: True if database was created or already exists, False on error
    """
    if "sqlite" in settings.get_database_url:
        # SQLite databases are created automatically
        return True
    
    try:
        # Connect to default PostgreSQL database
        conn = psycopg2.connect(
            host=settings.db_host,
            port=settings.db_port,
            user=settings.db_user,
            password=settings.db_password,
            database="postgres",
        )
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = conn.cursor()
        
        # Check if database exists
        cursor.execute(
            sql.SQL("SELECT 1 FROM pg_database WHERE datname = %s"),
            [settings.db_name]
        )
        
        if cursor.fetchone():
            print(f"Database '{settings.db_name}' already exists")
            return True
        
        # Create database
        cursor.execute(
            sql.SQL("CREATE DATABASE {}").format(
                sql.Identifier(settings.db_name)
            )
        )
        print(f"Database '{settings.db_name}' created successfully")
        
        cursor.close()
        conn.close()
        return True
        
    except psycopg2.Error as e:
        print(f"Error creating database: {e}")
        return False


def drop_database() -> bool:
    """
    Drop PostgreSQL database (use with caution!).
    
    Returns:
        bool: True on success, False on error
    """
    if "sqlite" in settings.get_database_url:
        # SQLite: delete the file
        db_file = settings.get_database_url.replace("sqlite:///", "")
        if os.path.exists(db_file):
            os.remove(db_file)
            print(f"SQLite database '{db_file}' deleted")
        return True
    
    try:
        conn = psycopg2.connect(
            host=settings.db_host,
            port=settings.db_port,
            user=settings.db_user,
            password=settings.db_password,
            database="postgres",
        )
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = conn.cursor()
        
        # Terminate all connections to the database
        cursor.execute(
            sql.SQL("""
                SELECT pg_terminate_backend(pg_stat_activity.pid)
                FROM pg_stat_activity
                WHERE pg_stat_activity.datname = %s
                AND pid <> pg_backend_pid()
            """),
            [settings.db_name]
        )
        
        # Drop database
        cursor.execute(
            sql.SQL("DROP DATABASE IF EXISTS {}").format(
                sql.Identifier(settings.db_name)
            )
        )
        print(f"Database '{settings.db_name}' dropped successfully")
        
        cursor.close()
        conn.close()
        return True
        
    except psycopg2.Error as e:
        print(f"Error dropping database: {e}")
        return False


def test_connection() -> bool:
    """
    Test database connection.
    
    Returns:
        bool: True if connection is successful, False otherwise
    """
    try:
        from .db import engine
        from sqlalchemy import text
        
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            if result.fetchone():
                print("Database connection successful!")
                return True
    except Exception as e:
        print(f"Database connection failed: {e}")
        return False


def reset_database() -> bool:
    """
    Reset database by dropping and recreating all tables.
    
    Returns:
        bool: True on success, False on error
    """
    try:
        from .db import engine
        from .models import Base
        
        # Drop all tables
        Base.metadata.drop_all(bind=engine)
        print("All tables dropped")
        
        # Create all tables
        Base.metadata.create_all(bind=engine)
        print("All tables created")
        
        return True
    except Exception as e:
        print(f"Error resetting database: {e}")
        return False
