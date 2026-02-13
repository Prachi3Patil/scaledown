from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str
    member_name: str
