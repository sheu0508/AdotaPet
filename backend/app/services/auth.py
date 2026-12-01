from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.entities import User
from app.repositories.users import UserRepository
from app.core.security import hash_password, verify_password, create_access_token
from app.schemas.auth import RegisterRequest, LoginRequest

def public_user(user):
    return {"id": user.id, "name": user.name, "email": user.email, "role": user.role, "phone": user.phone, "bio": user.bio, "city": user.city, "state": user.state, "avatarUrl": user.avatar_url}

def register(db: Session, data: RegisterRequest):
    if UserRepository.get_by_email(db, data.email):
        raise HTTPException(409, "E-mail já cadastrado")
    user = User(email=data.email, name=data.name.strip(), password=hash_password(data.password), role=data.role, phone=data.phone, bio=data.bio, city=data.city, state=data.state)
    UserRepository.create(db, user)
    token = create_access_token(user.id, user.email, user.name, user.role.value if hasattr(user.role, 'value') else user.role)
    return {"token": token, "user": public_user(user)}

def login(db: Session, data: LoginRequest):
    user = UserRepository.get_by_email(db, data.email)
    if not user or not verify_password(data.password, user.password):
        raise HTTPException(401, "E-mail ou senha inválidos")
    token = create_access_token(user.id, user.email, user.name, user.role.value if hasattr(user.role, 'value') else user.role)
    return {"token": token, "user": public_user(user)}
