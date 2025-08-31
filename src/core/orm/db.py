
from src.core.config import settings
from sqlalchemy.orm import mapped_column, Mapped, sessionmaker, Session, relationship
from typing import AsyncGenerator
from sqlalchemy import create_engine, ForeignKey
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession

from src.core.orm.base import Base, str_255, str_bool_default_true, str_bool_default_false

ASYNC_DATABASE_URL = f'postgresql+asyncpg://{settings.db.user}:{settings.db.password}@{settings.db.host}:{settings.db.port}/{settings.db.name}'
SYNC_DATABASE_URL = f'postgresql+psycopg2://{settings.db.user}:{settings.db.password}@{settings.db.host}:{settings.db.port}/{settings.db.name}'

sync_engine = create_engine(SYNC_DATABASE_URL, echo=True)
async_engine = create_async_engine(ASYNC_DATABASE_URL, echo=True)

async_session_maker = sessionmaker(async_engine, class_=AsyncSession, expire_on_commit=False)
sync_session_maker = sessionmaker(autocommit=False, autoflush=False, bind=sync_engine)

def get_sync_session():
    with Session(sync_engine) as session:
        yield session



class Role(Base):

    __tablename__ = "roles"

    name: Mapped[str_255]
    users: Mapped[list["User"]] = relationship(back_populates="role")

async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session

def create_db_and_tables():
    Base.metadata.create_all(sync_engine)