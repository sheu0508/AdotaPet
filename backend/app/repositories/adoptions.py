from sqlalchemy.orm import Session, joinedload
from app.models.entities import Adoption, AdoptionStatus, Animal, AnimalStatus

class AdoptionRepository:
    @staticmethod
    def get(db: Session, adoption_id: str):
        return db.query(Adoption).options(joinedload(Adoption.adopter), joinedload(Adoption.animal).joinedload(Animal.ngo), joinedload(Adoption.animal).joinedload(Animal.images)).filter(Adoption.id == adoption_id).first()
    @staticmethod
    def pending_duplicate(db: Session, adopter_id: str, animal_id: str):
        return db.query(Adoption).filter_by(adopter_id=adopter_id, animal_id=animal_id, status=AdoptionStatus.PENDING).first()
    @staticmethod
    def list_for_adopter(db: Session, adopter_id: str):
        return db.query(Adoption).options(joinedload(Adoption.adopter), joinedload(Adoption.animal).joinedload(Animal.ngo), joinedload(Adoption.animal).joinedload(Animal.images)).filter(Adoption.adopter_id == adopter_id).order_by(Adoption.created_at.desc()).all()
    @staticmethod
    def list_for_ngo(db: Session, ngo_id: str):
        return db.query(Adoption).options(joinedload(Adoption.adopter), joinedload(Adoption.animal).joinedload(Animal.ngo), joinedload(Adoption.animal).joinedload(Animal.images)).join(Adoption.animal).filter(Animal.ngo_id == ngo_id).order_by(Adoption.created_at.desc()).all()
