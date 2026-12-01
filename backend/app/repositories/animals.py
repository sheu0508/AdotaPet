from sqlalchemy import or_
from sqlalchemy.orm import Session, joinedload
from app.models.entities import Animal, AnimalStatus, AnimalSpecies

class AnimalRepository:
    @staticmethod
    def list_available(db: Session, search=None, species=None):
        q = db.query(Animal).options(joinedload(Animal.ngo), joinedload(Animal.images)).filter(Animal.status == AnimalStatus.AVAILABLE)
        if species: q = q.filter(Animal.species == species)
        if search:
            term = f"%{search}%"
            q = q.filter(or_(Animal.name.ilike(term), Animal.breed.ilike(term)))
        return q.order_by(Animal.created_at.desc()).all()
    @staticmethod
    def get(db: Session, animal_id: str):
        return db.query(Animal).options(joinedload(Animal.ngo), joinedload(Animal.images)).filter(Animal.id == animal_id).first()
    @staticmethod
    def create(db: Session, animal: Animal):
        db.add(animal); db.commit(); db.refresh(animal); return AnimalRepository.get(db, animal.id)
