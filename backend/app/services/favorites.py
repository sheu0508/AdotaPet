from fastapi import HTTPException
from app.models.entities import Favorite, UserRole
from app.repositories.favorites import FavoriteRepository
from app.repositories.animals import AnimalRepository

def favorite_dict(f):
    return {"id":f.id,"createdAt":f.created_at.isoformat(),"animal":{"id":f.animal.id,"name":f.animal.name,"species":f.animal.species,"breed":f.animal.breed,"status":f.animal.status,"images":[{"id":i.id,"url":i.url,"isPrimary":i.is_primary} for i in f.animal.images if i.is_primary]}}

def list_favorites(db,user):
    if user.role != UserRole.ADOPTER: raise HTTPException(403,"Apenas adotantes podem gerenciar favoritos")
    return [favorite_dict(f) for f in FavoriteRepository.list(db,user.id)]

def add(db,user,animal_id):
    if user.role != UserRole.ADOPTER: raise HTTPException(403,"Apenas adotantes podem gerenciar favoritos")
    if not AnimalRepository.get(db,animal_id): raise HTTPException(404,"Animal não encontrado")
    if FavoriteRepository.get(db,user.id,animal_id): raise HTTPException(409,"Animal já está nos favoritos")
    f=Favorite(user_id=user.id,animal_id=animal_id); db.add(f); db.commit(); db.refresh(f); return favorite_dict(FavoriteRepository.get(db,user.id,animal_id))

def remove(db,user,animal_id):
    if user.role != UserRole.ADOPTER: raise HTTPException(403,"Apenas adotantes podem gerenciar favoritos")
    f=FavoriteRepository.get(db,user.id,animal_id)
    if not f: raise HTTPException(404,"Favorito não encontrado")
    db.delete(f); db.commit()
