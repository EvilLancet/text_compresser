from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="LLM Service"
)

# Подключает HTTP-интерфейс сервиса обработки и очереди задач.
app.include_router(router)



