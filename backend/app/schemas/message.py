from pydantic import BaseModel, Field
from typing import Optional

class MessageCreate(BaseModel):
    adoptionId: str = Field(min_length=1)
    content: str = Field(min_length=1, max_length=2000)

class MessageOut(BaseModel):
    id: str
    content: str
    createdAt: str
    sender: dict
