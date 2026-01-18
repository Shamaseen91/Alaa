import uvicorn
from fastapi import FastAPI, HTTPException
from db.sessions import get_session
from routers.health import router as monitoring_router
from routers.students import router as users_router
from routers.students import router as material_router
from routers.model import students01 as APIstd
from db.models import students01 as DBstd
from routers.model import material01 as APImtl
from db.models import material01 as DBmtl
from typing import List
app = FastAPI(title="Database Controller APIs")
app.include_router(monitoring_router)
app.include_router(users_router)
app.include_router(material_router)

@app.get("/get_std", response_model=List[APIstd])
def get_std():
    with get_session() as session:
        std_list = session.query(DBstd).all()
        return [APIstd.model_validate(std) for std in std_list]
@app.get("/get_std/{std_no}", response_model=APIstd)
def get_std(std_no: int):
    with get_session() as session:
        std = session.query(DBstd).filter_by(std_no=std_no).first()
        if not std:
            raise HTTPException(status_code=404, detail="Record not found")
        return APIstd.model_validate(std)
@app.post("/new_students",response_model=APIstd)
def new_students(payload: APIstd):
    with get_session() as session:
        students01 = DBstd(**payload.dict())
        session.add(students01)
        session.commit()
    return payload

@app.delete("/delete_std/{std_no}", response_model=dict)
def delete_std(std_no: int):
    with get_session() as session:
        std = session.query(DBstd).filter_by(std_no=std_no).first()
        if not std:
            raise HTTPException(status_code=404, detail="Record not found")
        session.delete(std)
        session.commit()
    return {"detail": f"Record with id {std_no} has been deleted"}


@app.post("/new_marks", response_model=APImtl)
def post_mtl(payload: APImtl):
    with get_session() as session:
        material01 = DBmtl(**payload.dict())
        session.add(material01)
        session.commit()
    return payload
@app.put("/change_marks", response_model=APImtl)
def change_marks(payload: APImtl):
    with get_session() as session:
        material01 = session.query(DBmtl).filter_by(mtl_no=payload.mtl_no).first()
        if not material01:
            raise HTTPException(status_code=404, detail="Record not found")

        for key, value in payload.dict().items():
            setattr(material01, key, value)

        session.commit()
    return payload
def cli():
    pass

def main():
    uvicorn.run("apis:app", host="localhost", port=5200, reload=True)
    pass

if __name__ == '__main__':
    main()


