from fastapi import APIRouter
from app.database.config import create_schema, get_session, engine
from app.models.topic import Topic, Message
from sqlalchemy import select
from pydantic import BaseModel
router = APIRouter(prefix="/api/topics", tags=["Topics"])

@router.get("/")
async def get_topics():
    async_session = get_session() 
    async with async_session() as session:
        query = select(Topic)
        result = await session.execute(query)
        await session.commit()
        result = result.scalars().all()
        print("result ", result)
        return result

class RequestTopic(BaseModel):
    id: int
    name: str

@router.post("/")
async def create_topic(topic: RequestTopic):
    model_dump = topic.model_dump()
    async_session = get_session()
    async with async_session() as session:
        topic = Topic(**model_dump)
        session.add(topic)
        await session.commit()


@router.delete("/{id}")
async def delete_topic(id: int):
    async_session = get_session()
    async with async_session() as session:
        query = select(Topic).where(Topic.id == id)
        result = await session.execute(query)
        topic = result.scalar()
        if topic:
            await session.delete(topic)
        else:
            return "invalid id"
        await session.commit()


class RequestMessage(BaseModel):
    id: int
    content: str

@router.get("/{topic_id}/messages")
async def get_messages(topic_id: int):
    async_session = get_session() 
    async with async_session() as session:
        query = select(Message).where(Message.topic_id == topic_id)
        result = await session.execute(query)
        await session.commit()
        result = result.scalars().all()
        print("result ", result)
        return result

@router.post("/{topic_id}/messages")
async def create_message(topic_id: int, message: RequestMessage):
    model_dump = message.model_dump()
    model_dump['topic_id'] = topic_id

    async_session = get_session()
    async with async_session() as session:
        message = Message(**model_dump)

        session.add(message)
        await session.commit()


@router.delete("/messages/{message_id}")
async def delete_topic(message_id: int):
    async_session = get_session()
    async with async_session() as session:
        query = select(Message).where(Message.id == message_id)
        result = await session.execute(query)
        message = result.scalar()

        if message:
            await session.delete(message)
        else:
            return "invalid message id"

        await session.commit()
