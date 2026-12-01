from typing import Optional
from pydantic import BaseModel, Field
from app.models.entities import AdoptionStatus, AnimalStatus

class AdoptionCreate(BaseModel):
    animalId: str = Field(min_length=1)
    message: Optional[str] = Field(default=None, max_length=2000)

class UserShort(BaseModel):
    id: str
    name: str
    email: Optional[str] = None

class AdoptionAnimal(BaseModel):
    id: str
    name: str
    ngoId: str
    status: AnimalStatus
    ngo: dict
    images: list[dict]

class AdoptionOut(BaseModel):
    id: str
    status: AdoptionStatus
    message: Optional[str]
    createdAt: str
    updatedAt: str
    resolvedAt: Optional[str]
    adopter: UserShort
    animal: AdoptionAnimal
