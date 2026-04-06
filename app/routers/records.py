from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.db import SessionL
from app import models,schemas
from app.deps import check_role

r = APIRouter(prefix="/records")


def getDB():
    db = SessionL()
    try:
        yield db
    finally:
        db.close()


@r.post("/")
def addRec(data:schemas.recEnter, db:Session=Depends(getDB), x=Depends(check_role("admin"))):

    newOne = models.Record(**data.dict())

    db.add(newOne)
    db.commit()
    db.refresh(newOne)

    return {"msg":"record saved","data":newOne}


@r.get("/")
def getRec(type:str=None, category:str=None, page:int=1, size:int=5, db:Session=Depends(getDB), x=Depends(check_role("analyst"))):

    q = db.query(models.Record)

    if type:
        q = q.filter(models.Record.type==type)

    if category:
        q = q.filter(models.Record.category==category)

    total = q.count()

    dataList = q.offset((page-1)*size).limit(size).all()

    if not dataList:
        return {"msg":"nothing found","data":[]}

    return {
        "page":page,
        "size":size,
        "total":total,
        "data":dataList
    }


@r.put("/{rid}")
def updt(rid:int, data:schemas.recEnter, db:Session=Depends(getDB), x=Depends(check_role("admin"))):

    found = db.query(models.Record).filter(models.Record.id==rid).first()

    if not found:
        raise HTTPException(status_code=404,detail="record not there")

    for k,v in data.dict().items():
        setattr(found,k,v)

    db.commit()

    return {"msg":"updated done","data":found}


@r.delete("/{rid}")
def delRec(rid:int, db:Session=Depends(getDB), x=Depends(check_role("admin"))):

    rec = db.query(models.Record).filter(models.Record.id==rid).first()

    if not rec:
        raise HTTPException(status_code=404,detail="already gone or invalid id")

    db.delete(rec)
    db.commit()

    return {"msg":"deleted ok"}