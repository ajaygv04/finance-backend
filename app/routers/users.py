from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.db import SessionL
from app import models,schemas
from app.deps import check_role

r = APIRouter(prefix="/users")


def getDataB():
    db = SessionL()
    try:
        yield db
    finally:
        db.close()


@r.post("/")
def addingUser(data:schemas.userEnter, db:Session=Depends(getDataB), x=Depends(check_role("admin"))):

    usr = models.User(name=data.name, role=data.role, active=1)

    db.add(usr)
    db.commit()
    db.refresh(usr)

    return {"msg":"user added ok","data":usr}


@r.get("/")
def allUser(db:Session=Depends(getDataB), x=Depends(check_role("admin"))):

    all_u = db.query(models.User).all()

    if not all_u:
        return {"msg":"no users found yet","data":[]}

    return {"count":len(all_u),"data":all_u}


@r.put("/{uid}")
def editUser(uid:int, data:schemas.UserLO, db:Session=Depends(getDataB), x=Depends(check_role("admin"))):

    one = db.query(models.User).filter(models.User.id==uid).first()

    if not one:
        raise HTTPException(status_code=404,detail="user not found bro")

    one.name = data.name
    one.role = data.role
    one.active = data.active

    db.commit()

    return {"msg":"user updated","data":one}