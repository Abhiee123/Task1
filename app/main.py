from fastapi import FastAPI
from app.routes import router
from app.db.database import engine
from app.db import models
from app.logging import setup_logger

logger = setup_logger()
logger.info("Starting Pet Store API application.")
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Pet Store API",
    description="Pet Store backend with FastAPI + MYSQL",
    version="1.0.0"
)

app.include_router(router)