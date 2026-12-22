from fastapi import HTTPException
from sqlalchemy.orm import Session

from modules.users import repository, schemas


def create_user(db: Session, user: schemas.UserCreate):
    db_user = repository.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="邮箱已注册")
    return repository.create_user(db=db, user=user)


def get_users(db: Session, skip: int = 0, limit: int = 100):
    return repository.get_users(db, skip=skip, limit=limit)


def get_user(db: Session, user_id: int):
    db_user = repository.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="用户不存在")
    return db_user
