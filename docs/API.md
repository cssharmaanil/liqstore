# Liquor Store API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication

Most endpoints require authentication using JWT tokens. Include the token in the Authorization header:
```
Authorization: Bearer <token>
```

## Endpoints

### Authentication

#### Register
```http
POST /auth/register
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "securepassword",
  "date_of_birth": "1990-01-01T00:00:00"
}
```

**Response:**
```json
{
  "access_token": "eyJ...",
  "token_type": "bearer"
}
```

#### Login
```http
POST /auth/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "securepassword"
}
```

**Response:**
```json
{
  "access_token": "eyJ...",
  "token_type": "bearer"
}
```

#### Get Current User
```http
GET /auth/me
Authorization: Bearer <token>
```

### Products

#### Get Products
```http
GET /products?skip=0&limit=100&category=whiskey&search=scotch
```

**Query Parameters:**
- `skip`: Number of items to skip (default: 0)
- `limit`: Maximum number of items to return (default: 100, max: 100)
- `category`: Filter by category (optional)
- `search`: Search in name and description (optional)

#### Get Product by ID
```http
GET /products/{product_id}
```

#### Create Product (Admin only)
```http
POST /products
Authorization: Bearer <admin_token>
Content-Type: application/json

{
  "name": "Premium Whiskey",
  "description": "Aged 12 years",
  "price": 49.99,
  "category": "whiskey",
  "in_stock": true,
  "alcohol_content": 40.0,
  "volume_ml": 750
}
```

#### Update Product (Admin only)
```http
PUT /products/{product_id}
Authorization: Bearer <admin_token>
Content-Type: application/json

{
  "name": "Updated Product Name",
  "price": 59.99,
  ...
}
```

#### Delete Product (Admin only)
```http
DELETE /products/{product_id}
Authorization: Bearer <admin_token>
```

### Cart

#### Get Cart
```http
GET /cart
Authorization: Bearer <token>
```

**Response:**
```json
{
  "items": [
    {
      "id": 1,
      "product": {...},
      "store": {...},
      "quantity": 2
    }
  ],
  "total": 99.98
}
```

#### Add to Cart
```http
POST /cart/add
Authorization: Bearer <token>
Content-Type: application/json

{
  "product_id": 1,
  "store_id": 1,
  "quantity": 2
}
```

#### Update Cart Item
```http
PUT /cart/items/{item_id}?quantity=3
Authorization: Bearer <token>
```

#### Remove Cart Item
```http
DELETE /cart/items/{item_id}
Authorization: Bearer <token>
```

### Orders

#### Get Orders
```http
GET /orders
Authorization: Bearer <token>
```

#### Get Order by ID
```http
GET /orders/{order_id}
Authorization: Bearer <token>
```

#### Create Order
```http
POST /orders
Authorization: Bearer <token>
Content-Type: application/json

{
  "store_id": 1,
  "shipping_address": "123 Main St, City, State, ZIP",
  "items": [
    {
      "product_id": 1,
      "quantity": 2,
      "price": 49.99
    }
  ]
}
```

### Stores

#### Get Stores
```http
GET /stores
```

#### Get Store by ID
```http
GET /stores/{store_id}
```

### Admin

#### Get Statistics
```http
GET /admin/stats
Authorization: Bearer <admin_token>
```

**Response:**
```json
{
  "total_products": 150,
  "total_orders": 500,
  "total_revenue": 50000.00,
  "pending_orders": 10
}
```

#### Get All Products (Admin)
```http
GET /admin/products
Authorization: Bearer <admin_token>
```

#### Get All Orders (Admin)
```http
GET /admin/orders
Authorization: Bearer <admin_token>
```

#### Update Order Status (Admin)
```http
PUT /admin/orders/{order_id}
Authorization: Bearer <admin_token>
Content-Type: application/json

{
  "status": "processing"
}
```

**Status values:** `pending`, `processing`, `ready`, `completed`, `cancelled`

### Users

#### Get Current User Info
```http
GET /users/me
Authorization: Bearer <token>
```

## Error Responses

All errors follow this format:
```json
{
  "detail": "Error message"
}
```

**Status Codes:**
- `200`: Success
- `201`: Created
- `400`: Bad Request
- `401`: Unauthorized
- `403`: Forbidden
- `404`: Not Found
- `500`: Internal Server Error

