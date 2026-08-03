from fastapi import FastAPI

from app.api.routes import router
from app.core.settings import get_settings

settings = get_settings()

app = FastAPI(title=settings.poc_app_name)
app.include_router(router)