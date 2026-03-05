from fastapi import FastAPI
from .routes import router
from .logging_config import setup_logging

setup_logging()

app = FastAPI(title="api-gateway")

app.include_router(router)