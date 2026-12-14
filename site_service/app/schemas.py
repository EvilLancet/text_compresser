from pydantic import BaseModel, UUID4, Field
import os

# Значение задаётся при запуске и используется Pydantic для проверки текста в запросе.
MAX_TEXT_LENGTH = int(os.getenv("MAX_TEXT_LENGTH", 1000))

# Модель запроса для сокращения текста
class TextRequest(BaseModel):
    text: str = Field(max_length=MAX_TEXT_LENGTH)
    compression: str

# Модель запроса для обращения к служебным сервисам LLM
class UserId(BaseModel):
    # Идентификатор связывает служебный запрос с задачами одного пользователя.
    user_id: UUID4
