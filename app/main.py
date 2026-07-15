from fastapi import FastAPI

from app.core.config import settings

app = FastAPI(
    title="Task API",
    description="API para gestão de tarefas",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Bem-vindo à Task API!",
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION
    }