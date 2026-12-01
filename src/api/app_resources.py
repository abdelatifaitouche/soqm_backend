from dataclasses import dataclass
from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession


@dataclass(frozen=True)
class AppResources:
    session_factory: async_sessionmaker[AsyncSession]
