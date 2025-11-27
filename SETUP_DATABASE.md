# Database Setup Instructions

## Quick Setup

### 1. Create .env file in backend directory

Create `backend/.env` with this content:

```env
DATABASE_URL=postgresql://anilkumarsharma@localhost:5432/liquorstore
SECRET_KEY=your-secret-key-change-in-production-12345
CORS_ORIGINS=http://localhost:3000
```

### 2. Run Seed Script

```bash
cd backend
source venv/bin/activate
python seed_data.py
```

### 3. Restart Backend Server

The backend server needs to be restarted to pick up the new database connection.

## Admin Login Credentials

After running the seed script, you can login with:

- **Email:** `admin@liquorstore.com`
- **Password:** `admin123`

## How to Test Admin Login

1. Go to: http://localhost:3000/auth/login
2. Enter:
   - Email: `admin@liquorstore.com`
   - Password: `admin123`
3. Click "Login"
4. You'll be redirected to the admin dashboard at: http://localhost:3000/admin

## Admin Features

Once logged in as admin, you can:
- View admin dashboard with statistics
- Manage products (add, edit, delete)
- View and manage orders
- Access all admin endpoints


