from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.api.deps import current_user
from app.schemas.adoption import AdoptionCreate
from app.services import adoptions
router=APIRouter(prefix="/adoptions",tags=["Adoções"])
@router.get("/my")
def my_route(db:Session=Depends(get_db),user=Depends(current_user)):
    return {"success":True,"data":adoptions.list_for_adopter(db,user),"message":"Histórico de adoções carregado com sucesso"}
@router.get("")
def ngo_route(db:Session=Depends(get_db),user=Depends(current_user)):
    return {"success":True,"data":adoptions.list_for_ngo(db,user),"message":"Solicitações listadas com sucesso"}
@router.post("",status_code=201)
def create_route(data:AdoptionCreate,db:Session=Depends(get_db),user=Depends(current_user)):
    return {"success":True,"data":adoptions.create(db,user,data.animalId,data.message),"message":"Solicitação de adoção enviada com sucesso"}
@router.patch("/{adoption_id}/approve")
def approve_route(adoption_id:str,db:Session=Depends(get_db),user=Depends(current_user)):
    return {"success":True,"data":adoptions.approve(db,user,adoption_id),"message":"Adoção aprovada com sucesso"}
@router.patch("/{adoption_id}/reject")
def reject_route(adoption_id:str,db:Session=Depends(get_db),user=Depends(current_user)):
    return {"success":True,"data":adoptions.reject(db,user,adoption_id),"message":"Solicitação rejeitada"}
@router.patch("/{adoption_id}/cancel")
def cancel_route(adoption_id:str,db:Session=Depends(get_db),user=Depends(current_user)):
    return {"success":True,"data":adoptions.cancel(db,user,adoption_id),"message":"Solicitação cancelada"}
