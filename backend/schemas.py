from pydantic import BaseModel
from typing import Optional

class TaskRequest(BaseModel):
    error_log: str
    stack_trace: str
    user_feedback: str = ""

class TaskResponse(BaseModel):
    id: int
    status: str
    error_log: str
    stack_trace: str
    user_feedback: str
    diagnostic: Optional[dict] = None
    patch: Optional[str] = None
    test: Optional[str] = None
    review: Optional[str] = None
    created_at: str
