from typing import Optional
from pydantic import BaseModel, Field, ConfigDict
from app.models.entities import AnimalSpecies, AnimalGender, AnimalSize, AnimalStatus

class AnimalCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    species: AnimalSpecies
    breed: Optional[str] = Field(default=None, max_length=100)
    age: Optional[int] = Field(default=None, ge=0)
    gender: AnimalGender
    size: AnimalSize = AnimalSize.MEDIUM
    description: Optional[str] = Field(default=None, max_length=1000)
    isVaccinated: bool = False
    isNeutered: bool = False

class AnimalUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    species: Optional[AnimalSpecies] = None
    breed: Optional[str] = Field(default=None, max_length=100)
    age: Optional[int] = Field(default=None, ge=0)
    gender: Optional[AnimalGender] = None
    size: Optional[AnimalSize] = None
    description: Optional[str] = Field(default=None, max_length=1000)
    isVaccinated: Optional[bool] = None
    isNeutered: Optional[bool] = None
    status: Optional[AnimalStatus] = None

class ImageOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    url: str
    isPrimary: bool

class NgoShort(BaseModel):
    id: str
    name: str
    email: str
    city: Optional[str] = None
    state: Optional[str] = None

class AnimalOut(BaseModel):
    id: str
    name: str
    species: AnimalSpecies
    breed: Optional[str]
    age: Optional[int]
    gender: AnimalGender
    size: AnimalSize
    description: Optional[str]
    status: AnimalStatus
    isVaccinated: bool
    isNeutered: bool
    ngoId: str
    createdAt: str
    updatedAt: str
    ngo: NgoShort
    images: list[ImageOut]
