from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from models import OrderStatus, UserRole

# User Schemas
class UserBase(BaseModel):
    name: str
    email: EmailStr
    date_of_birth: datetime

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    role: UserRole
    created_at: datetime

    class Config:
        from_attributes = True

# Product Schemas
class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    category: Optional[str] = None
    image_url: Optional[str] = None
    in_stock: bool = True
    alcohol_content: Optional[float] = None
    volume_ml: Optional[int] = None

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    category: Optional[str] = None
    image_url: Optional[str] = None
    in_stock: Optional[bool] = None
    alcohol_content: Optional[float] = None
    volume_ml: Optional[int] = None
class ProductCreate(ProductBase):
    pass

class ProductResponse(ProductBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Store Schemas
class StoreBase(BaseModel):
    name: str
    address: str
    city: str
    state: str
    zip: str
    phone: Optional[str] = None

class StoreCreate(StoreBase):
    pass

class StoreResponse(StoreBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Order Schemas
class OrderItemBase(BaseModel):
    product_id: int
    quantity: int
    price: float

class OrderItemResponse(OrderItemBase):
    id: int
    product: ProductResponse

    class Config:
        from_attributes = True

class OrderBase(BaseModel):
    store_id: int
    shipping_address: Optional[str] = None

class OrderCreate(OrderBase):
    items: List[OrderItemBase]

class OrderResponse(BaseModel):
    id: int
    order_number: str
    user_id: int
    store_id: int
    status: OrderStatus
    total: float
    shipping_address: Optional[str]
    created_at: datetime
    items: List[OrderItemResponse]
    user: Optional[UserResponse] = None
    store: Optional[StoreResponse] = None

    class Config:
        from_attributes = True

# Cart Schemas
class CartItemBase(BaseModel):
    product_id: int
    store_id: int
    quantity: int

class CartItemCreate(CartItemBase):
    pass

class CartItemResponse(BaseModel):
    id: int
    product: ProductResponse
    store: StoreResponse
    quantity: int

    class Config:
        from_attributes = True

class CartResponse(BaseModel):
    items: List[CartItemResponse]
    total: float

# Auth Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

