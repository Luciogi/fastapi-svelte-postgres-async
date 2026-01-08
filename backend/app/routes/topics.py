from fastapi import APIRouter
from app.database.config import create_schema, get_session, engine
from app.models.topic import Topic, Message
from sqlalchemy import select

router = APIRouter(prefix="/api/topics", tags=["Topics"])

@router.get("/topic")
async def get_topics():
    async_session = get_session() 
    async with async_session() as session:
        query = select(Topic)
        result = await session.execute(query)
        await session.commit()
        result = result.scalars().all()
        print("result ", result)
        return result
