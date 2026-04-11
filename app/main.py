from fastapi import FastAPI
from app.core.config import settings
from app.api.v1 import health_router

app = FastAPI(title=settings.APP_NAME)

API_PREFIX = "/api/v1"

app.include_router(health_router.router,    prefix=API_PREFIX)
