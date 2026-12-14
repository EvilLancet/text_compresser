from pydantic import BaseModel, UUID4, Field
import os

class CompressRequest(BaseModel):
    text: str
    # user_id связывает запрос с задачей, которую можно отменить отдельно.
    user_id: str
    compression: str


class UserId(BaseModel):
    user_id: str


# Ответ обработки содержит признак успеха и полученный от модели текст.
class CompressResponse(BaseModel):
    success: bool
    text: str
