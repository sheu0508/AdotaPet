from datetime import datetime, timezone
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.entities import Adoption, AdoptionStatus, AnimalStatus, UserRole
from app.repositories.adoptions import AdoptionRepository
from app.repositories.animals import AnimalRepository

def adoption_dict(a):
    return {"id":a.id,"status":a.status,"message":a.message,"createdAt":a.created_at.isoformat(),"updatedAt":a.updated_at.isoformat(),"resolvedAt":a.resolved_at.isoformat() if a.resolved_at else None,"adopter":{"id":a.adopter.id,"name":a.adopter.name,"email":a.adopter.email},"animal":{"id":a.animal.id,"name":a.animal.name,"ngoId":a.animal.ngo_id,"status":a.animal.status,"ngo":{"id":a.animal.ngo.id,"name":a.animal.ngo.name},"images":[{"url":i.url} for i in a.animal.images if i.is_primary]}}

def create(db, user, animal_id, message=None):
    if user.role != UserRole.ADOPTER: raise HTTPException(403, "Apenas adotantes podem solicitar adoção")
    animal = AnimalRepository.get(db, animal_id)
    if not animal: raise HTTPException(404, "Animal não encontrado")
    if animal.status != AnimalStatus.AVAILABLE: raise HTTPException(409, "Este animal não está disponível para adoção")
    if AdoptionRepository.pending_duplicate(db, user.id, animal_id): raise HTTPException(409, "Você já possui uma solicitação pendente para este animal")
    a = Adoption(adopter_id=user.id, animal_id=animal_id, message=message, status=AdoptionStatus.PENDING)
    db.add(a); db.commit()
    return adoption_dict(AdoptionRepository.get(db, a.id))

def list_for_adopter(db, user):
    if user.role != UserRole.ADOPTER: raise HTTPException(403, "Acesso restrito a adotantes")
    return [adoption_dict(a) for a in AdoptionRepository.list_for_adopter(db,user.id)]

def list_for_ngo(db, user):
    if user.role not in (UserRole.NGO, UserRole.ADMIN): raise HTTPException(403, "Acesso restrito a ONGs")
    return [adoption_dict(a) for a in AdoptionRepository.list_for_ngo(db,user.id)]

def approve(db, user, adoption_id):
    if user.role not in (UserRole.NGO, UserRole.ADMIN): raise HTTPException(403, "Apenas ONGs podem aprovar adoções")
    a = AdoptionRepository.get(db, adoption_id)
    if not a: raise HTTPException(404, "Solicitação de adoção não encontrada")
    if a.animal.ngo_id != user.id and user.role != UserRole.ADMIN: raise HTTPException(403, "Você não tem permissão para aprovar esta solicitação")
    if a.status != AdoptionStatus.PENDING: raise HTTPException(409, "Apenas solicitações pendentes podem ser aprovadas")
    now=datetime.now(timezone.utc); a.status=AdoptionStatus.APPROVED; a.resolved_at=now; a.animal.status=AnimalStatus.ADOPTED
    others=db.query(Adoption).filter(Adoption.animal_id==a.animal_id, Adoption.status==AdoptionStatus.PENDING, Adoption.id!=a.id).all()
    for other in others: other.status=AdoptionStatus.REJECTED; other.resolved_at=now
    db.commit()
    return adoption_dict(AdoptionRepository.get(db,a.id))

def reject(db, user, adoption_id):
    if user.role not in (UserRole.NGO, UserRole.ADMIN): raise HTTPException(403, "Apenas ONGs podem rejeitar adoções")
    a=AdoptionRepository.get(db,adoption_id)
    if not a: raise HTTPException(404,"Solicitação de adoção não encontrada")
    if a.animal.ngo_id != user.id and user.role != UserRole.ADMIN: raise HTTPException(403,"Você não tem permissão para rejeitar esta solicitação")
    if a.status != AdoptionStatus.PENDING: raise HTTPException(409,"Apenas solicitações pendentes podem ser rejeitadas")
    a.status=AdoptionStatus.REJECTED; a.resolved_at=datetime.now(timezone.utc); db.commit()
    return adoption_dict(AdoptionRepository.get(db,a.id))

def cancel(db, user, adoption_id):
    if user.role != UserRole.ADOPTER: raise HTTPException(403,"Apenas adotantes podem cancelar solicitações")
    a=AdoptionRepository.get(db,adoption_id)
    if not a: raise HTTPException(404,"Solicitação de adoção não encontrada")
    if a.adopter_id != user.id: raise HTTPException(403,"Você não tem permissão para cancelar esta solicitação")
    if a.status == AdoptionStatus.APPROVED: raise HTTPException(409,"Não é possível cancelar uma adoção já aprovada")
    if a.status != AdoptionStatus.PENDING: raise HTTPException(409,"Apenas solicitações pendentes podem ser canceladas")
    a.status=AdoptionStatus.CANCELLED; db.commit()
    return adoption_dict(AdoptionRepository.get(db,a.id))
