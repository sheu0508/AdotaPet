from datetime import datetime, timezone
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.entities import Animal, AnimalStatus, UserRole
from app.repositories.animals import AnimalRepository

def animal_dict(a):
    return {"id":a.id,"name":a.name,"species":a.species,"breed":a.breed,"age":a.age,"gender":a.gender,"size":a.size,"description":a.description,"status":a.status,"isVaccinated":a.is_vaccinated,"isNeutered":a.is_neutered,"ngoId":a.ngo_id,"createdAt":a.created_at.isoformat(),"updatedAt":a.updated_at.isoformat(),"ngo":{"id":a.ngo.id,"name":a.ngo.name,"email":a.ngo.email,"city":a.ngo.city,"state":a.ngo.state},"images":[{"id":i.id,"url":i.url,"isPrimary":i.is_primary} for i in a.images]}

def list_animals(db, search=None, species=None):
    return [animal_dict(a) for a in AnimalRepository.list_available(db, search, species)]

def get_animal(db, animal_id):
    a = AnimalRepository.get(db, animal_id)
    if not a: raise HTTPException(404, "Animal não encontrado")
    return animal_dict(a)

def create_animal(db, user, data):
    if user.role not in (UserRole.NGO, UserRole.ADMIN): raise HTTPException(403, "Acesso restrito a ONGs")
    a = Animal(name=data.name.strip(), species=data.species, breed=data.breed, age=data.age, gender=data.gender, size=data.size, description=data.description, is_vaccinated=data.isVaccinated, is_neutered=data.isNeutered, status=AnimalStatus.AVAILABLE, ngo_id=user.id)
    return animal_dict(AnimalRepository.create(db, a))

def update_animal(db, user, animal_id, data):
    a = AnimalRepository.get(db, animal_id)
    if not a: raise HTTPException(404, "Animal não encontrado")
    if a.ngo_id != user.id and user.role != UserRole.ADMIN: raise HTTPException(403, "Você não tem permissão para editar este animal")
    payload = data.model_dump(exclude_unset=True)
    mapping = {"isVaccinated":"is_vaccinated","isNeutered":"is_neutered"}
    for k,v in payload.items(): setattr(a, mapping.get(k,k), v)
    db.commit(); db.refresh(a)
    return animal_dict(AnimalRepository.get(db, animal_id))

def delete_animal(db, user, animal_id):
    a = AnimalRepository.get(db, animal_id)
    if not a: raise HTTPException(404, "Animal não encontrado")
    if a.ngo_id != user.id and user.role != UserRole.ADMIN: raise HTTPException(403, "Você não tem permissão para excluir este animal")
    db.delete(a); db.commit()
