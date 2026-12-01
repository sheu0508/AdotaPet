from sqlalchemy.orm import Session, joinedload
from app.models.entities import Favorite, Animal
class FavoriteRepository:
    @staticmethod
    def get(db, user_id, animal_id):
        return db.query(Favorite).filter_by(user_id=user_id, animal_id=animal_id).first()
    @staticmethod
    def list(db, user_id):
        return db.query(Favorite).options(joinedload(Favorite.animal).joinedload(Animal.images)).filter(Favorite.user_id == user_id).order_by(Favorite.created_at.desc()).all()
