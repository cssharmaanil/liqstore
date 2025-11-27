from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import CartItem, Product, Store, User
from schemas import CartResponse, CartItemResponse, CartItemCreate, ProductResponse, StoreResponse
from auth import get_current_user

router = APIRouter()

@router.get("/", response_model=CartResponse)
async def get_cart(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    cart_items = db.query(CartItem).filter(CartItem.user_id == current_user.id).all()
    
    items_response = []
    total = 0
    
    for item in cart_items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        store = db.query(Store).filter(Store.id == item.store_id).first()
        
        if product and store:
            items_response.append(CartItemResponse(
                id=item.id,
                product=ProductResponse.model_validate(product),
                store=StoreResponse.model_validate(store),
                quantity=item.quantity
            ))
            total += product.price * item.quantity
    
    return CartResponse(items=items_response, total=total)

@router.post("/add", response_model=CartItemResponse)
async def add_to_cart(
    cart_item: CartItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Check if product exists
    product = db.query(Product).filter(Product.id == cart_item.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Check if store exists
    store = db.query(Store).filter(Store.id == cart_item.store_id).first()
    if not store:
        raise HTTPException(status_code=404, detail="Store not found")
    
    # Check if item already exists in cart
    existing_item = db.query(CartItem).filter(
        CartItem.user_id == current_user.id,
        CartItem.product_id == cart_item.product_id,
        CartItem.store_id == cart_item.store_id
    ).first()
    
    if existing_item:
        existing_item.quantity += cart_item.quantity
        db.commit()
        db.refresh(existing_item)
        product = db.query(Product).filter(Product.id == existing_item.product_id).first()
        store = db.query(Store).filter(Store.id == existing_item.store_id).first()
        return CartItemResponse(
            id=existing_item.id,
            product=ProductResponse.model_validate(product),
            store=StoreResponse.model_validate(store),
            quantity=existing_item.quantity
        )
    else:
        db_cart_item = CartItem(
            user_id=current_user.id,
            product_id=cart_item.product_id,
            store_id=cart_item.store_id,
            quantity=cart_item.quantity
        )
        db.add(db_cart_item)
        db.commit()
        db.refresh(db_cart_item)
        product = db.query(Product).filter(Product.id == db_cart_item.product_id).first()
        store = db.query(Store).filter(Store.id == db_cart_item.store_id).first()
        return CartItemResponse(
            id=db_cart_item.id,
            product=ProductResponse.model_validate(product),
            store=StoreResponse.model_validate(store),
            quantity=db_cart_item.quantity
        )

@router.put("/items/{item_id}", response_model=CartItemResponse)
async def update_cart_item(
    item_id: int,
    quantity: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    cart_item = db.query(CartItem).filter(
        CartItem.id == item_id,
        CartItem.user_id == current_user.id
    ).first()
    
    if not cart_item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    
    cart_item.quantity = quantity
    db.commit()
    db.refresh(cart_item)
    
    product = db.query(Product).filter(Product.id == cart_item.product_id).first()
    store = db.query(Store).filter(Store.id == cart_item.store_id).first()
    
    return CartItemResponse(
        id=cart_item.id,
        product=ProductResponse.model_validate(product),
        store=StoreResponse.model_validate(store),
        quantity=cart_item.quantity
    )

@router.delete("/items/{item_id}")
async def remove_cart_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    cart_item = db.query(CartItem).filter(
        CartItem.id == item_id,
        CartItem.user_id == current_user.id
    ).first()
    
    if not cart_item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    
    db.delete(cart_item)
    db.commit()
    return {"message": "Item removed from cart"}

