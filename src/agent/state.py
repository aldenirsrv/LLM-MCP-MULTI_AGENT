from pydantic import BaseModel, Field
from typing import List


class GlobalState(BaseModel):
    user_id: str
    session_id: str
    original_query: str
    logs: List[str] = Field(default_factory=list)
    sql: str | None = None