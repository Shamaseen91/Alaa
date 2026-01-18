from fastapi import APIRouter

from db.models import students01 as DBstd
from db.sessions import get_session
from routers.model import students01 as APIstd

router = APIRouter(prefix="/new_students", tags=["std"])


@router.post("", response_model=APIstd)
def post_std(payload: APIstd):
    with get_session() as session:
        students01 = DBstd(**payload.dict())
        session.add(students01)
        session.commit()
    return payload
