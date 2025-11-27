from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import Store
from schemas import StoreResponse

router = APIRouter()

@router.get("/", response_model=List[StoreResponse])
async def get_stores(db: Session = Depends(get_db)):
    stores = db.query(Store).all()
    return stores

@router.get("/{store_id}", response_model=StoreResponse)
async def get_store(store_id: int, db: Session = Depends(get_db)):
    store = db.query(Store).filter(Store.id == store_id).first()
    if not store:
        raise HTTPException(status_code=404, detail="Store not found")
    return store

