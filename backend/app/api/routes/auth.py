from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.auth import RegisterRequest, LoginRequest
from app.services.auth import register, login, public_user
from app.api.deps import current_user

router=APIRouter(prefix="/auth",tags=["Autenticação"])
@router.post("/register",status_code=201)
def register_route(data:RegisterRequest,db:Session=Depends(get_db)):
    return {"success":True,"data":register(db,data),"message":"Conta criada com sucesso"}
@router.post("/login")
def login_route(data:LoginRequest,db:Session=Depends(get_db)):
    return {"success":True,"data":login(db,data),"message":"Login realizado com sucesso"}
@router.get("/me")
def me(user=Depends(current_user)):
    return {"success":True,"data":public_user(user),"message":"Dados do usuário autenticado"}
