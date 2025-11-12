from pydantic import BaseModel


class TextToSqlRequest(BaseModel):
    query: str
    session_id: str | None = None