from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.api.deps import current_user
from app.services.favorites import list_favorites,add,remove
router=APIRouter(prefix="/favorites",tags=["Favoritos"])
@router.get("")
def list_route(db:Session=Depends(get_db),user=Depends(current_user)):
    return {"success":True,"data":list_favorites(db,user),"message":"Favoritos listados com sucesso"}
@router.post("/{animal_id}",status_code=201)
def add_route(animal_id:str,db:Session=Depends(get_db),user=Depends(current_user)):
    return {"success":True,"data":add(db,user,animal_id),"message":"Animal adicionado aos favoritos"}
@router.delete("/{animal_id}",status_code=204)
def remove_route(animal_id:str,db:Session=Depends(get_db),user=Depends(current_user)):
    remove(db,user,animal_id); return None
