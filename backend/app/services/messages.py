from fastapi import HTTPException
from app.models.entities import Message, UserRole
from app.repositories.messages import MessageRepository

def assert_participant(db, adoption_id, user_id):
    a=MessageRepository.adoption(db,adoption_id)
    if not a: raise HTTPException(404,"Adoção não encontrada")
    if a.adopter_id != user_id and a.animal.ngo_id != user_id: raise HTTPException(403,"Você não participa desta conversa")
    return a

def message_dict(m):
    return {"id":m.id,"content":m.content,"createdAt":m.created_at.isoformat(),"sender":{"id":m.sender.id,"name":m.sender.name}}

def send(db,user,adoption_id,content):
    assert_participant(db,adoption_id,user.id)
    m=Message(sender_id=user.id,adoption_id=adoption_id,content=content.strip()); db.add(m); db.commit(); db.refresh(m); return message_dict(MessageRepository.list(db,adoption_id)[-1])

def get(db,user,adoption_id):
    assert_participant(db,adoption_id,user.id); return [message_dict(m) for m in MessageRepository.list(db,adoption_id)]

def conversations_for_adopter(db,user):
    from app.repositories.adoptions import AdoptionRepository
    if user.role != UserRole.ADOPTER: raise HTTPException(403,"Acesso restrito a adotantes")
    result=[]
    for a in AdoptionRepository.list_for_adopter(db,user.id):
        last=sorted(a.messages,key=lambda x:x.created_at,reverse=True)[0] if a.messages else None
        result.append({"adoptionId":a.id,"status":a.status,"animal":{"id":a.animal.id,"name":a.animal.name},"ngo":{"id":a.animal.ngo.id,"name":a.animal.ngo.name},"lastMessage":last.content if last else None})
    return result

def conversations_for_ngo(db,user):
    from app.repositories.adoptions import AdoptionRepository
    if user.role not in (UserRole.NGO,UserRole.ADMIN): raise HTTPException(403,"Acesso restrito a ONGs")
    result=[]
    for a in AdoptionRepository.list_for_ngo(db,user.id):
        last=sorted(a.messages,key=lambda x:x.created_at,reverse=True)[0] if a.messages else None
        result.append({"adoptionId":a.id,"status":a.status,"adopter":{"id":a.adopter.id,"name":a.adopter.name},"animal":{"id":a.animal.id,"name":a.animal.name},"lastMessage":last.content if last else None})
    return result
