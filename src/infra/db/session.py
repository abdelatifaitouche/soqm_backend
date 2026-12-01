from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from src.core.config import settings
from sqlalchemy import URL


def build_url(drivername: str) -> URL:
    return URL.create(
        drivername=drivername,
        database=settings.POSTGRES_DB,
        username=settings.POSTGRES_USER,
        password=settings.POSTGRES_PASSWORD,
        host=settings.POSTGRES_HOST,
        port=settings.POSTGRES_PORT,
    )


def sqlalchemy_sync_engine():
    return


def sqlalchemy_async_engine():
    return create_async_engine(
        url=build_url("postgresql+asyncpg"),
        pool_size=5,  # Keeping this as 5 connections since not a lot trafic we will be using
        max_overflow=10,
        pool_timeout=30,
        pool_recycle=1800,
        pool_pre_ping=True,
    )
