from fastapi import FastAPI
from contextlib import asynccontextmanager
from presentation.api.router import api_router

import logging

@asynccontextmanager
async def runApp(app: FastAPI):
    logging.info("App Started")
    yield
    logging.info("App closed")




app = FastAPI(lifespan=runApp)

app.include_router(api_router)