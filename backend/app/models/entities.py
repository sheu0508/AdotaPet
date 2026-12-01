from __future__ import annotations
from datetime import datetime, timezone
from enum import Enum
from typing import Optional
import uuid

from sqlalchemy import Boolean, DateTime, Enum as SAEnum, ForeignKey, Index, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


def new_id() -> str:
    return str(uuid.uuid4())


def now_utc() -> datetime:
    return datetime.now(timezone.utc)

class UserRole(str, Enum):
    ADOPTER = "ADOPTER"
    NGO = "NGO"
    ADMIN = "ADMIN"

class AdoptionStatus(str, Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    CANCELLED = "CANCELLED"

class AnimalStatus(str, Enum):
    AVAILABLE = "AVAILABLE"
    PENDING = "PENDING"
    ADOPTED = "ADOPTED"

class AnimalSpecies(str, Enum):
    DOG = "DOG"
    CAT = "CAT"
    BIRD = "BIRD"
    RABBIT = "RABBIT"
    OTHER = "OTHER"

class AnimalSize(str, Enum):
    SMALL = "SMALL"
    MEDIUM = "MEDIUM"
    LARGE = "LARGE"

class AnimalGender(str, Enum):
    MALE = "MALE"
    FEMALE = "FEMALE"

class User(Base):
    __tablename__ = "users"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_id)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    password: Mapped[str] = mapped_column(String(500), nullable=False)
    role: Mapped[UserRole] = mapped_column(SAEnum(UserRole), default=UserRole.ADOPTER, nullable=False, index=True)
    phone: Mapped[Optional[str]] = mapped_column(String(30))
    bio: Mapped[Optional[str]] = mapped_column(String(500))
    city: Mapped[Optional[str]] = mapped_column(String(100))
    state: Mapped[Optional[str]] = mapped_column(String(2))
    avatar_url: Mapped[Optional[str]] = mapped_column(String(500))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc, onupdate=now_utc)

    animals: Mapped[list["Animal"]] = relationship(back_populates="ngo", cascade="all, delete-orphan")
    adoptions: Mapped[list["Adoption"]] = relationship(back_populates="adopter", cascade="all, delete-orphan")
    favorites: Mapped[list["Favorite"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    sent_messages: Mapped[list["Message"]] = relationship(back_populates="sender", cascade="all, delete-orphan")

class Animal(Base):
    __tablename__ = "animals"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_id)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    species: Mapped[AnimalSpecies] = mapped_column(SAEnum(AnimalSpecies), nullable=False, index=True)
    breed: Mapped[Optional[str]] = mapped_column(String(100))
    age: Mapped[Optional[int]] = mapped_column(Integer)
    gender: Mapped[AnimalGender] = mapped_column(SAEnum(AnimalGender), nullable=False)
    size: Mapped[AnimalSize] = mapped_column(SAEnum(AnimalSize), nullable=False, default=AnimalSize.MEDIUM)
    description: Mapped[Optional[str]] = mapped_column(Text)
    status: Mapped[AnimalStatus] = mapped_column(SAEnum(AnimalStatus), nullable=False, default=AnimalStatus.AVAILABLE, index=True)
    is_vaccinated: Mapped[bool] = mapped_column(Boolean, default=False)
    is_neutered: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc, onupdate=now_utc)
    ngo_id: Mapped[str] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)

    ngo: Mapped[User] = relationship(back_populates="animals")
    images: Mapped[list["Image"]] = relationship(back_populates="animal", cascade="all, delete-orphan")
    adoptions: Mapped[list["Adoption"]] = relationship(back_populates="animal", cascade="all, delete-orphan")
    favorites: Mapped[list["Favorite"]] = relationship(back_populates="animal", cascade="all, delete-orphan")

class Adoption(Base):
    __tablename__ = "adoptions"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_id)
    status: Mapped[AdoptionStatus] = mapped_column(SAEnum(AdoptionStatus), nullable=False, default=AdoptionStatus.PENDING, index=True)
    message: Mapped[Optional[str]] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc, onupdate=now_utc)
    resolved_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True))
    adopter_id: Mapped[str] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    animal_id: Mapped[str] = mapped_column(ForeignKey("animals.id", ondelete="CASCADE"), nullable=False, index=True)

    adopter: Mapped[User] = relationship(back_populates="adoptions")
    animal: Mapped[Animal] = relationship(back_populates="adoptions")
    messages: Mapped[list["Message"]] = relationship(back_populates="adoption", cascade="all, delete-orphan")

class Favorite(Base):
    __tablename__ = "favorites"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_id)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    animal_id: Mapped[str] = mapped_column(ForeignKey("animals.id", ondelete="CASCADE"), nullable=False)
    user: Mapped[User] = relationship(back_populates="favorites")
    animal: Mapped[Animal] = relationship(back_populates="favorites")
    __table_args__ = (UniqueConstraint("user_id", "animal_id", name="uq_favorite_user_animal"),)

class Image(Base):
    __tablename__ = "images"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_id)
    url: Mapped[str] = mapped_column(String(1000), nullable=False)
    key: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    is_primary: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)
    animal_id: Mapped[Optional[str]] = mapped_column(ForeignKey("animals.id", ondelete="CASCADE"))
    animal: Mapped[Optional[Animal]] = relationship(back_populates="images")

class Message(Base):
    __tablename__ = "messages"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_id)
    content: Mapped[str] = mapped_column(String(2000), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)
    sender_id: Mapped[str] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    adoption_id: Mapped[str] = mapped_column(ForeignKey("adoptions.id", ondelete="CASCADE"), nullable=False, index=True)
    sender: Mapped[User] = relationship(back_populates="sent_messages")
    adoption: Mapped[Adoption] = relationship(back_populates="messages")

Index("ix_animals_status_species", Animal.status, Animal.species)
