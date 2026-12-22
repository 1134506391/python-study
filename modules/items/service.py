from sqlalchemy.orm import Session

from modules.items import repository, schemas


def get_items(db: Session, skip: int = 0, limit: int = 100):
    return repository.get_items(db, skip=skip, limit=limit)


def create_item(db: Session, item: schemas.ItemCreate, user_id: int):
    return repository.create_item(db=db, item=item, user_id=user_id)
