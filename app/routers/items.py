from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db
from app.models import User
from app.security import get_current_user

router = APIRouter(prefix="/items", tags=["items"])


@router.post("", response_model=schemas.ItemPublic, status_code=status.HTTP_201_CREATED)
def create_item(
    item: schemas.ItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return crud.create_item(db, owner_id=current_user.id, item=item)


@router.get("", response_model=list[schemas.ItemPublic])
def list_items(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return crud.get_items(db, owner_id=current_user.id, skip=skip, limit=limit)


@router.get("/{item_id}", response_model=schemas.ItemPublic)
def get_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    db_item = crud.get_item_by_id(db, owner_id=current_user.id, item_id=item_id)
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    return db_item


@router.put("/{item_id}", response_model=schemas.ItemPublic)
def update_item(
    item_id: int,
    payload: schemas.ItemUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    db_item = crud.get_item_by_id(db, owner_id=current_user.id, item_id=item_id)
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    return crud.update_item(db, db_item, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    db_item = crud.get_item_by_id(db, owner_id=current_user.id, item_id=item_id)
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    crud.delete_item(db, db_item)
    return None
