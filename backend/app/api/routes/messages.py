from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.api.deps import current_user
from app.schemas.message import MessageCreate
from app.services import messages
router=APIRouter(prefix="/messages",tags=["Mensagens"])
@router.get("/my")
def my_route(db:Session=Depends(get_db),user=Depends(current_user)):
    return {"success":True,"data":messages.conversations_for_adopter(db,user),"message":"Conversas carregadas com sucesso"}
@router.get("/adoption/{adoption_id}")
def get_route(adoption_id:str,db:Session=Depends(get_db),user=Depends(current_user)):
    return {"success":True,"data":messages.get(db,user,adoption_id),"message":"Mensagens carregadas com sucesso"}
@router.get("")
def ngo_route(db:Session=Depends(get_db),user=Depends(current_user)):
    return {"success":True,"data":messages.conversations_for_ngo(db,user),"message":"Conversas carregadas com sucesso"}
@router.post("",status_code=201)
def send_route(data:MessageCreate,db:Session=Depends(get_db),user=Depends(current_user)):
    return {"success":True,"data":messages.send(db,user,data.adoptionId,data.content),"message":"Mensagem enviada"}
