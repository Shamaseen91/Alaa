from fastapi import APIRouter

from db.models import material01 as DBmtl
from db.sessions import get_session
from routers.model import material01 as APImtl

router = APIRouter(prefix="/new_marks", tags=["mtl"])


@router.post("", response_model=APImtl)
def post_mtl(payload: APImtl):
    with get_session() as session:
        material01 = DBmtl(**payload.dict())
        session.add(material01)
        session.commit()
    return payload