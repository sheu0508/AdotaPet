from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, UploadFile, File
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.api.deps import current_user, require_ngo
from app.schemas.animal import AnimalCreate, AnimalUpdate
from app.models.entities import AnimalSpecies, Image
from app.services.animals import list_animals,get_animal,create_animal,update_animal,delete_animal
from app.core.config import ANIMAL_UPLOAD_DIR, PORT
import uuid, shutil

router=APIRouter(prefix="/animals",tags=["Animais"])
@router.get("")
def list_route(search:Optional[str]=None,species:Optional[AnimalSpecies]=None,db:Session=Depends(get_db),user=Depends(current_user)):
    return {"success":True,"data":list_animals(db,search,species),"message":"Animais listados com sucesso"}
@router.get("/{animal_id}")
def get_route(animal_id:str,db:Session=Depends(get_db),user=Depends(current_user)):
    return {"success":True,"data":get_animal(db,animal_id),"message":"Animal encontrado"}
@router.post("",status_code=201)
def create_route(data:AnimalCreate,db:Session=Depends(get_db),user=Depends(require_ngo)):
    return {"success":True,"data":create_animal(db,user,data),"message":"Animal cadastrado com sucesso"}
@router.put("/{animal_id}")
def update_route(animal_id:str,data:AnimalUpdate,db:Session=Depends(get_db),user=Depends(require_ngo)):
    return {"success":True,"data":update_animal(db,user,animal_id,data),"message":"Animal atualizado com sucesso"}
@router.delete("/{animal_id}",status_code=204)
def delete_route(animal_id:str,db:Session=Depends(get_db),user=Depends(require_ngo)):
    delete_animal(db,user,animal_id); return None
@router.post("/{animal_id}/images",status_code=201)
def upload_image(animal_id:str,image:UploadFile=File(...),db:Session=Depends(get_db),user=Depends(require_ngo)):
    animal = __import__('app.repositories.animals',fromlist=['AnimalRepository']).AnimalRepository.get(db,animal_id)
    if not animal: raise HTTPException(404,"Animal não encontrado")
    if animal.ngo_id != user.id and user.role.value != "ADMIN": raise HTTPException(403,"Você não tem permissão para enviar imagens para este animal")
    ext = (image.filename or '').split('.')[-1].lower() or 'jpg'
    filename=f"{uuid.uuid4()}.{ext}"
    path=ANIMAL_UPLOAD_DIR/filename
    with path.open('wb') as buffer: shutil.copyfileobj(image.file,buffer)
    count=db.query(Image).filter(Image.animal_id==animal_id).count()
    item=Image(url=f"http://localhost:{PORT}/uploads/animals/{filename}",key=filename,is_primary=count==0,animal_id=animal_id)
    db.add(item); db.commit(); db.refresh(item)
    return {"success":True,"data":{"id":item.id,"url":item.url,"isPrimary":item.is_primary},"message":"Imagem enviada com sucesso"}
