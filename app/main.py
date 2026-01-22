from fastapi import FastAPI
from app.core.config import APP_NAME, APP_ENV
from app.core.database import engine
from app.models.base import Base
from app.api.routes.users import router as user_router
from app.api.routes.files import router as file_router


app = FastAPI(title=APP_NAME)

Base.metadata.create_all(bind=engine)

app.include_router(user_router)
app.include_router(file_router)

@app.get("/")
def root():
    return {
        "message": "File Storage Service is running",
        "environment": APP_ENV
    }
