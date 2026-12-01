from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.repositories.users import UserRepository
from app.core.security import decode_access_token
from app.models.entities import UserRole

bearer = HTTPBearer(auto_error=False)

def current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer), db: Session = Depends(get_db)):
    if not credentials: raise HTTPException(401,"Token de autenticação não fornecido")
    try: payload=decode_access_token(credentials.credentials)
    except Exception: raise HTTPException(401,"Token de autenticação inválido ou expirado")
    user=UserRepository.get_by_id(db,payload.get("sub"))
    if not user: raise HTTPException(401,"Usuário não encontrado")
    return user

def require_ngo(user=Depends(current_user)):
    if user.role not in (UserRole.NGO, UserRole.ADMIN): raise HTTPException(403,"Acesso restrito a ONGs")
    return user
