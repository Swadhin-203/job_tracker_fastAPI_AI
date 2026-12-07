from fastapi import FastAPI,Depends
from app.core.config import settings
from typing import Annotated

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from sqlalchemy import text


app=FastAPI(title=settings.app_name)

@app.get("/")
async def home():
    return {"message":"Welcome to the Job Tracker API"}


@app.get("/health")
async def health(db:Annotated[AsyncSession,Depends(get_db)]):
    await db.execute(text("SELECT 1"))
    return{"status":"ok","database":"Ok"}