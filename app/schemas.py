from pydantic import BaseModel, Field, validator

class userEnter(BaseModel):
    name:str = Field(..., min_length=2)
    role:str

    @validator("role")
    def check_role(cls,v):
        if v not in ["admin","analyst","viewer"]:
            raise ValueError("role must be admin/analyst/viewer")
        return v


class UserLO(BaseModel):
    id:int
    name:str
    role:str
    active:int

    class Config:
        ormMode = True


class recEnter(BaseModel):
    amount:float = Field(..., gt=0)
    type:str
    category:str
    date:str
    note:str
    user_id:int

    @validator("type")
    def check_type(cls,v):
        if v not in ["income","expense"]:
            raise ValueError("type must be income or expense")
        return v


class RecordLO(BaseModel):
    id:int
    amount:float
    type:str
    category:str
    date:str
    note:str
    user_id:int

    class Config:
        ormMode = True