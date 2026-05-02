from sqlalchemy import select
from sqlalchemy.orm import Session

from app import models, schemas


def get_user_by_email(db: Session, email: str):
    return db.scalar(select(models.User).where(models.User.email == email))


def create_user(db: Session, user: schemas.UserCreate, hashed_password: str):
    db_user = models.User(email=user.email, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def create_item(db: Session, owner_id: int, item: schemas.ItemCreate):
    db_item = models.Item(**item.model_dump(), owner_id=owner_id)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def get_items(db: Session, owner_id: int, skip: int = 0, limit: int = 100):
    stmt = (
        select(models.Item)
        .where(models.Item.owner_id == owner_id)
        .offset(skip)
        .limit(limit)
        .order_by(models.Item.id)
    )
    return list(db.scalars(stmt))


def get_item_by_id(db: Session, owner_id: int, item_id: int):
    stmt = select(models.Item).where(models.Item.id == item_id, models.Item.owner_id == owner_id)
    return db.scalar(stmt)


def update_item(db: Session, db_item: models.Item, item_update: schemas.ItemUpdate):
    update_data = item_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_item, key, value)
    db.commit()
    db.refresh(db_item)
    return db_item


def delete_item(db: Session, db_item: models.Item):
    db.delete(db_item)
    db.commit()
