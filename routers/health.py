from fastapi import APIRouter
from fastapi import  Path, Query

router = APIRouter(prefix="/health", tags=["monitoring"])


@router.get("/health")  # https:\\www.jaf.com\
def get_health():
    return {"status": "ok"}


@router.get("/health/{itemid}")  # https:\\www.jaf.com\
def get_health(
        itemid: int = Path(gt=0, description="Item ID", examples=[1234567890]),
        name: str | None = Query(None, description="Username", min_length=5, max_length=50)
):
    return {"itemid": itemid, "name01": name}
