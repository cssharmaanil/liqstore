# Data Storage Guide

This document explains where all data is stored in the Liquor Store application.

## Frontend Storage (Browser)

### 1. Authentication Token
**Location:** Browser `localStorage`  
**Key:** `auth_token`  
**File:** `frontend/lib/auth.ts`

```typescript
// Stored in browser localStorage
localStorage.setItem('auth_token', 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...')
```

**What's stored:**
- JWT access token (expires after 30 minutes)
- Token is sent with every API request in `Authorization: Bearer <token>` header

**How to view:**
- Open browser DevTools (F12)
- Go to Application/Storage tab
- Check Local Storage → `http://localhost:3000`
- Look for key: `auth_token`

**When it's cleared:**
- User clicks "Logout" button
- Token expires (after 30 minutes)
- User manually clears browser storage

### 2. Age Verification
**Location:** Browser `sessionStorage`  
**Key:** `age_verified`  
**File:** `frontend/app/verify-age/page.tsx`

```typescript
// Stored in browser sessionStorage (cleared when tab closes)
sessionStorage.setItem('age_verified', 'true')
```

**What's stored:**
- Boolean flag indicating user has verified they're 21+
- Only persists for the current browser session

**When it's cleared:**
- Browser tab/window is closed
- User clears session storage

## Backend Storage (PostgreSQL Database)

### Database Location
**Connection:** Configured in `backend/.env`  
**Default:** `postgresql://user:password@localhost:5432/liquorstore`

### Tables and Data Storage

#### 1. Users Table (`users`)
**Stores:**
- User ID (primary key)
- Name
- Email (unique)
- **Hashed password** (bcrypt, never stored in plain text)
- Date of birth
- Role (user/admin)
- Created/updated timestamps

**Location:** `backend/models.py` → `User` model

```sql
SELECT * FROM users;
-- Shows all registered users (passwords are hashed)
```

#### 2. Products Table (`products`)
**Stores:**
- Product ID
- Name, description
- Price
- Category
- Image URL
- Stock status
- Alcohol content, volume
- Timestamps

**Location:** `backend/models.py` → `Product` model

#### 3. Orders Table (`orders`)
**Stores:**
- Order ID
- Order number (unique)
- User ID (foreign key to users)
- Store ID (foreign key to stores)
- Status (pending/processing/ready/completed/cancelled)
- Total amount
- Shipping address
- Timestamps

**Location:** `backend/models.py` → `Order` model

#### 4. Cart Items Table (`cart_items`)
**Stores:**
- Cart item ID
- User ID (foreign key)
- Product ID (foreign key)
- Store ID (foreign key)
- Quantity
- Timestamps

**Note:** Cart items are stored in database, not localStorage, so they persist across devices/sessions.

**Location:** `backend/models.py` → `CartItem` model

#### 5. Stores Table (`stores`)
**Stores:**
- Store ID
- Name, address, city, state, ZIP
- Phone number
- Timestamps

**Location:** `backend/models.py` → `Store` model

## Data Flow

### Login Process:
1. User enters email/password → Frontend form
2. Frontend sends to → `POST /auth/login`
3. Backend validates → Checks `users` table in PostgreSQL
4. Backend returns → JWT token
5. Frontend stores → `localStorage.setItem('auth_token', token)`
6. Token used for → All subsequent API requests

### Registration Process:
1. User fills form → Frontend
2. Frontend sends to → `POST /auth/register`
3. Backend creates user → Inserts into `users` table
4. Password is hashed → Using bcrypt (never stored plain text)
5. Backend returns → JWT token
6. Frontend stores → `localStorage.setItem('auth_token', token)`

### Cart Process:
1. User adds item → Frontend sends to `POST /cart/add`
2. Backend stores → `cart_items` table in PostgreSQL
3. Cart persists → Across devices (if same user account)
4. User views cart → `GET /cart` reads from database

## Security Notes

### Passwords
- **Never stored in plain text**
- Hashed using bcrypt (one-way encryption)
- Original password cannot be recovered
- Stored in: `users.hashed_password` column

### Tokens
- JWT tokens contain user email (not password)
- Tokens expire after 30 minutes
- Tokens are signed with SECRET_KEY
- Stored in: Browser localStorage (client-side)

### Database Access
- Requires PostgreSQL connection
- Connection string in: `backend/.env` → `DATABASE_URL`
- Credentials should be kept secure

## Viewing Stored Data

### Frontend (Browser):
```javascript
// In browser console:
localStorage.getItem('auth_token')  // View auth token
sessionStorage.getItem('age_verified')  // View age verification
```

### Backend (Database):
```bash
# Connect to PostgreSQL
psql -U your_username -d liquorstore

# View users
SELECT id, name, email, role, created_at FROM users;

# View products
SELECT * FROM products;

# View orders
SELECT * FROM orders;

# View cart items
SELECT * FROM cart_items;
```

## Environment Variables

### Frontend
**File:** `frontend/.env.local`
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Backend
**File:** `backend/.env`
```env
DATABASE_URL=postgresql://user:password@localhost:5432/liquorstore
SECRET_KEY=your-secret-key-for-jwt-tokens
CORS_ORIGINS=http://localhost:3000
```

## Summary

| Data Type | Storage Location | Persistence |
|-----------|----------------|-------------|
| Auth Token | Browser localStorage | Until logout/expiry |
| Age Verification | Browser sessionStorage | Current session only |
| User Accounts | PostgreSQL `users` table | Permanent |
| Passwords (hashed) | PostgreSQL `users` table | Permanent |
| Products | PostgreSQL `products` table | Permanent |
| Orders | PostgreSQL `orders` table | Permanent |
| Cart Items | PostgreSQL `cart_items` table | Until checkout/clear |
| Stores | PostgreSQL `stores` table | Permanent |

## Important Notes

1. **No sensitive data in localStorage** - Only JWT tokens (which expire)
2. **Passwords are hashed** - Never stored in plain text
3. **Cart is database-backed** - Persists across devices
4. **Age verification is session-only** - Must re-verify if tab closes
5. **All user data in PostgreSQL** - Centralized, secure storage

