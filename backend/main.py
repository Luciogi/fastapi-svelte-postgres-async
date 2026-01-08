import uvicorn
import asyncio
from dotenv import load_dotenv
from fastapi import FastAPI, Depends
from app.database.config import create_schema
from fastapi import APIRouter
from app.routes.topics import router as topic_router

PROJECT_NAME="Svelte-proj1"

app = FastAPI(tile=PROJECT_NAME, description="svelte-proj1", version="0.0.1")


@app.get("/")
async def root():
    return { "message": f"Welcome to {PROJECT_NAME}" } 

app.include_router(topic_router)

if __name__ == "__main__":
    asyncio.run(create_schema())
    load_dotenv()

    uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True)
