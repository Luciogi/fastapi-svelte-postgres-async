from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base

from app.models.topic import Base

DATABASE_URL = "postgresql+asyncpg://postgres:postgres@localhost:5432/svelte_proj1"

engine = create_async_engine(DATABASE_URL, echo=True)

async def create_schema():
    print("creating schema")
    async with engine.begin() as conn:
       # await conn.run_sync(Base.metadata.drop_all)
       await conn.run_sync(lambda sync_conn: Base.metadata.create_all(bind=sync_conn))
       print("created schema")

def get_session():
    async_session = sessionmaker(
        engine, expire_on_commit=False, class_=AsyncSession
    )
    return async_session
