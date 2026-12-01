from sqlalchemy.orm import Session, joinedload
from app.models.entities import Message, Adoption, Animal
class MessageRepository:
    @staticmethod
    def adoption(db, adoption_id):
        return db.query(Adoption).options(joinedload(Adoption.animal)).filter(Adoption.id == adoption_id).first()
    @staticmethod
    def list(db, adoption_id):
        return db.query(Message).options(joinedload(Message.sender)).filter(Message.adoption_id == adoption_id).order_by(Message.created_at.asc()).all()
