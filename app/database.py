import os

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession



DATABASE_HOST = os.environ.get("DB_HOST")
DATABASE_PORT = os.environ.get("DB_PORT")
DATABASE_USER = os.environ.get("DB_USER")
DATABASE_PASSWORD = os.environ.get("DB_PASSWORD")
DATABASE_NAME = os.environ.get("DB_NAME")


# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", f"postgresql://{DATABASE_USER}:{DATABASE_PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}?application_name=fastapi")
USE_ASYNC = os.getenv("USE_ASYNC", "false").lower() == "true"

Base = declarative_base()

if USE_ASYNC:
    # Async configuration
    ASYNC_DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://")
    ASYNC_DATABASE_URL = ASYNC_DATABASE_URL.replace("?application_name=fastapi", "")
    async_engine = create_async_engine(
        ASYNC_DATABASE_URL,
        pool_size=10,
        max_overflow=20,
        pool_pre_ping=True,
        connect_args={"server_settings": {"application_name": "fastapi"}},
    )
    
    AsyncSessionLocal = sessionmaker(
        bind=async_engine,
        class_=AsyncSession,
        expire_on_commit=True,
        autoflush=True,
        autocommit=False
    )
    
    # Dependency for async sessions
    async def get_db():
        async with AsyncSessionLocal() as session:
            yield session
    
else:
    # Sync configuration
    sync_engine = create_engine(
        DATABASE_URL,
        pool_size=10,
        max_overflow=20,
        pool_pre_ping=True
    )
    
    SessionLocal = sessionmaker(
        bind=sync_engine,
        autoflush=True,
        autocommit=False,
        expire_on_commit=True
    )
    
    # Dependency for sync sessions
    def get_db():
        db = SessionLocal()
        try:
            yield db
        finally:
            db.close()