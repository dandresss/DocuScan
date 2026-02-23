from contextlib import asynccontextmanager
from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app:FastAPI):
    #---------startup------------
    client = AsyncIOMotorClient(settings.mongo_url)  #this handles a pool of connection
    app.state.db = client[settings.mongo_db_name]
    yield/save
    #---------shutdown------------
    client.close()


app = FastAPI(title= "DocuScan API" ,lifespan=lifespan)


