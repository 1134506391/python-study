from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from db.session import get_db
from modules.items import schemas, service

router = APIRouter()


@router.post("/users/{user_id}/items/", response_model=schemas.ItemOut)
def create_item_for_user(
    user_id: int,
    item: schemas.ItemCreate,
    db: Session = Depends(get_db),
):
    return service.create_item(db=db, item=item, user_id=user_id)


@router.get("/items/", response_model=list[schemas.ItemOut])
def read_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return service.get_items(db, skip=skip, limit=limit)
