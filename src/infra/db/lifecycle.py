from contextlib import asynccontextmanager
from .session import sqlalchemy_async_engine
from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncEngine
from sqlalchemy import text


async def ping_database(engine: AsyncEngine):
    async with engine.connect() as conn:
        await conn.execute(text("SELECT 1"))


@asynccontextmanager
async def async_database():
    engine = sqlalchemy_async_engine()
    try:
        await ping_database(engine)
        yield async_sessionmaker(
            bind=engine,
            expire_on_commit=False,
            autoflush=False,
            autocommit=False,
        )
    finally:
        await engine.dispose()
