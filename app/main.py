from fastapi import FastAPI

app = FastAPI(
    title="Task API",
    description="API para gestão de tarefas",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Bem-vindo à Task API!"
    }