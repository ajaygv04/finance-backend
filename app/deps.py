from fastapi import Header,HTTPException

def check_role(level:str):

    def inside(role: str = Header(None)):

        if not role:
            raise HTTPException(status_code=401,detail="hmm.. role header missing")

        if role=="viewer":
            if level!="viewer":
                raise HTTPException(status_code=403,detail="you cant do that as viewer")

        if role=="analyst":
            if level=="admin":
                raise HTTPException(status_code=403,detail="admin stuff only")

        return role

    return inside