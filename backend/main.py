from fastapi import FastAPI, Depends
from app.database.config import create_schema, get_session, engine
from app.models.topic import Topic, Message
# from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
# from sqlalchemy.orm import sessionmaker

PROJECT_NAME="Svelte-proj1"

app = FastAPI(tile=PROJECT_NAME, description="svelte-proj1", version="0.0.1")

@app.get("/")
async def root():
    return { "message": f"Welcome to {PROJECT_NAME}" } 

@app.get("/topic")
async def get_topics():
    async_session = get_session() 
    async with async_session() as session:
        query = select(Topic)
        result = await session.execute(query)
        await session.commit()
        result = result.scalars().all()
        print("result ", result)
        return result

if __name__ == "__main__":
    import uvicorn
    import asyncio
    from dotenv import load_dotenv

    asyncio.run(create_schema())

    load_dotenv()
    uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True)
