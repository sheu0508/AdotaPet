from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.api.deps import current_user
from app.core.config import AVATAR_UPLOAD_DIR, PORT
import uuid, shutil
router=APIRouter(prefix="/users",tags=["Usuários"])
@router.get("/me")
def profile(db:Session=Depends(get_db),user=Depends(current_user)):
    if user.role.value == "ADOPTER":
        return {"success":True,"data":{"id":user.id,"name":user.name,"email":user.email,"avatarUrl":user.avatar_url,"role":"ADOPTER","stats":{"interests":len(user.favorites),"adoptions":sum(1 for a in user.adoptions if a.status.value=="APPROVED")}},"message":"Perfil carregado"}
    return {"success":True,"data":{"id":user.id,"name":user.name,"email":user.email,"avatarUrl":user.avatar_url,"role":user.role,"stats":{"availableAnimals":sum(1 for a in user.animals if a.status.value=="AVAILABLE"),"adoptedAnimals":sum(1 for a in user.animals if a.status.value=="ADOPTED")}},"message":"Perfil carregado"}
@router.post("/avatar")
def avatar(file:UploadFile=File(...),db:Session=Depends(get_db),user=Depends(current_user)):
    ext=(file.filename or '').split('.')[-1].lower() or 'jpg'; filename=f"{uuid.uuid4()}.{ext}"; path=AVATAR_UPLOAD_DIR/filename
    with path.open('wb') as buffer: shutil.copyfileobj(file.file,buffer)
    user.avatar_url=f"http://localhost:{PORT}/uploads/avatars/{filename}"; db.commit(); db.refresh(user)
    return {"success":True,"data":{"avatarUrl":user.avatar_url},"message":"Avatar atualizado"}
