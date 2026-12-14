from fastapi import APIRouter, HTTPException
from app.schemas import UserId, CompressRequest
from app.llm_queue import ai_queue
from app.prompts import COMPRESSION_LEVELS

router = APIRouter()

@router.post("/stop")
async def stop(data: UserId):
    # Очередь прерывает активную задачу пользователя или пропускает ожидающую.
    ai_queue.cancel(data.user_id)
    return {"success": True}

@router.post("/add_to_queue")
async def process_text(data: CompressRequest):
    try:
        result = await ai_queue.add_request(payload=data)
        return {"result": result, "success": True}
    except Exception as error:
        # Возвращает основному сервису единый HTTP-статус для ошибок обработки.
        detail = str(error) or type(error).__name__
        raise HTTPException(status_code=502, detail=detail) from error

@router.get("/get_wait_time")
async def get_wait_time():
    result = ai_queue.get_wait_time()
    return {"wait_seconds": result}

@router.get("/levels")
async def get_levels():
    # Клиенту нужны только поля для списка выбора; инструкция модели остаётся внутри сервиса.
    return {
        "success": True,
        "items": [
            {
                "id": level["id"],
                "name": level["name"],
                "percent": level["percent"]
            }
            for level in COMPRESSION_LEVELS
        ]
    }
 
