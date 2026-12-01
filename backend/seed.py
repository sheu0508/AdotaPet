from sqlalchemy.orm import Session
from app.db.base import Base
from app.db.session import engine, SessionLocal
from app.models.entities import User, Animal, Favorite, Adoption, Image, UserRole, AnimalSpecies, AnimalGender, AnimalSize, AnimalStatus, AdoptionStatus
from app.core.security import hash_password

Base.metadata.create_all(bind=engine)
db=SessionLocal()
try:
    db.query(Favorite).delete(); db.query(Adoption).delete(); db.query(Image).delete(); db.query(Animal).delete(); db.query(User).delete(); db.commit()
    admin=User(email='admin@adotapet.com',name='Administrador',password=hash_password('Admin@123'),role=UserRole.ADMIN,city='São Paulo',state='SP')
    ong1=User(email='amigos@adotapet.com',name='ONG Amigos dos Animais',password=hash_password('Ong@123'),role=UserRole.NGO,phone='(11) 91234-5678',bio='Resgatamos e reabilitamos animais abandonados desde 2010.',city='São Paulo',state='SP')
    ong2=User(email='patinhas@adotapet.com',name='ONG Patinhas Felizes',password=hash_password('Ong@123'),role=UserRole.NGO,phone='(21) 98765-4321',bio='Trabalhamos para encontrar lares amorosos para cães e gatos.',city='Rio de Janeiro',state='RJ')
    joao=User(email='joao@email.com',name='João Silva',password=hash_password('Joao@123'),role=UserRole.ADOPTER,phone='(11) 99999-1111',city='São Paulo',state='SP')
    maria=User(email='maria@email.com',name='Maria Oliveira',password=hash_password('Maria@123'),role=UserRole.ADOPTER,phone='(21) 99999-2222',city='Rio de Janeiro',state='RJ')
    db.add_all([admin,ong1,ong2,joao,maria]); db.commit()
    animals=[
        Animal(name='Mel',species=AnimalSpecies.DOG,breed='Labrador mix',age=24,gender=AnimalGender.FEMALE,size=AnimalSize.MEDIUM,description='Mel é doce, brincalhona e adora crianças. Vacinada e vermifugada.',is_vaccinated=True,is_neutered=True,ngo_id=ong1.id),
        Animal(name='Thor',species=AnimalSpecies.DOG,breed='Pastor Alemão mix',age=36,gender=AnimalGender.MALE,size=AnimalSize.LARGE,description='Thor é leal e protetor. Precisa de espaço para correr e muito carinho.',is_vaccinated=True,is_neutered=False,ngo_id=ong1.id),
        Animal(name='Luna',species=AnimalSpecies.CAT,breed='Siamês mix',age=18,gender=AnimalGender.FEMALE,size=AnimalSize.SMALL,description='Luna é curiosa e independente. Ótima para apartamento.',is_vaccinated=True,is_neutered=True,ngo_id=ong1.id),
        Animal(name='Bob',species=AnimalSpecies.DOG,breed='SRD',age=8,gender=AnimalGender.MALE,size=AnimalSize.SMALL,description='Bob é um filhotinho resgatado da rua. Muito sociável e saudável.',is_vaccinated=True,is_neutered=False,ngo_id=ong2.id),
        Animal(name='Mia',species=AnimalSpecies.CAT,breed='Persa mix',age=48,gender=AnimalGender.FEMALE,size=AnimalSize.SMALL,description='Mia é carinhosa e tranquila. Ideal para quem busca companhia.',status=AnimalStatus.PENDING,is_vaccinated=True,is_neutered=True,ngo_id=ong2.id),
    ]
    db.add_all(animals); db.commit()
    for a,url,key in zip(animals,[
        'https://images.unsplash.com/photo-1633722715463-d30f4f325e24?w=600','https://images.unsplash.com/photo-1568572933382-74d440642117?w=600','https://images.unsplash.com/photo-1513360371669-4adf3dd7dff8?w=600','https://images.unsplash.com/photo-1587300003388-59208cc962cb?w=600','https://images.unsplash.com/photo-1574158622682-e40e69881006?w=600'],['mel-primary.jpg','thor-primary.jpg','luna-primary.jpg','bob-primary.jpg','mia-primary.jpg']):
        db.add(Image(url=url,key=key,is_primary=True,animal_id=a.id))
    db.commit()
    db.add_all([Favorite(user_id=joao.id,animal_id=animals[0].id),Favorite(user_id=joao.id,animal_id=animals[1].id),Favorite(user_id=maria.id,animal_id=animals[2].id),Favorite(user_id=maria.id,animal_id=animals[4].id)])
    db.add_all([Adoption(adopter_id=joao.id,animal_id=animals[0].id,message='Olá! Tenho quintal grande e muito amor para dar. Posso visitar?'),Adoption(adopter_id=maria.id,animal_id=animals[4].id,message='Amo gatos persas! Moro em apartamento e trabalho em casa.')])
    db.commit()
    print('Seed concluído. Usuários: admin@adotapet.com/Admin@123, amigos@adotapet.com/Ong@123, patinhas@adotapet.com/Ong@123, joao@email.com/Joao@123, maria@email.com/Maria@123')
finally:
    db.close()
