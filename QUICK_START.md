# Quick Start Guide

## ✅ What's Been Created

### 1. Product Management Pages
- **Add Product:** `/admin/products/new` - Form to create new products
- **Edit Product:** `/admin/products/[id]/edit` - Form to update existing products
- **List Products:** `/admin/products` - View all products with edit/delete options

### 2. Seed Data Script
- **Location:** `backend/seed_data.py`
- **Creates:** 2 users, 3 stores, 16 products for testing

## 🚀 How to Run

### Step 1: Set Up Database (if not done)
```bash
# Install PostgreSQL (if needed)
# macOS: brew install postgresql@14
# Then: brew services start postgresql@14

# Create database
createdb liquorstore
```

### Step 2: Configure Backend
```bash
cd backend
# Edit .env file with your database credentials
# DATABASE_URL=postgresql://your_username:your_password@localhost:5432/liquorstore
```

### Step 3: Seed the Database
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
python seed_data.py
```

This creates:
- **Admin:** admin@liquorstore.com / admin123
- **User:** test@example.com / test123
- **3 Stores** (Galleria, Houston, Dallas)
- **16 Products** (Whiskey, Wine, Beer, Vodka, Rum, Tequila, Gifts)

### Step 4: Start Backend Server
```bash
cd backend
source venv/bin/activate
# Uncomment the database table creation line in main.py first:
# Base.metadata.create_all(bind=engine)
uvicorn main:app --reload
```
Backend runs at: http://localhost:8000

### Step 5: Start Frontend Server
```bash
cd frontend
npm run dev
```
Frontend runs at: http://localhost:3000

## 🧪 Testing

### 1. Login as Admin
- Go to http://localhost:3000/auth/login
- Email: `admin@liquorstore.com`
- Password: `admin123`
- Navigate to Admin Dashboard

### 2. Add a Product
- Go to Admin → Manage Products
- Click "Add New Product"
- Fill in the form:
  - Name, Description, Price
  - Category (Wine, Spirits, Beer, etc.)
  - Image URL (optional)
  - Alcohol Content, Volume (optional)
  - Stock status
- Click "Create Product"

### 3. Edit a Product
- Go to Admin → Manage Products
- Click "Edit" on any product
- Update any fields
- Click "Save Changes"

### 4. Browse Products
- Login as regular user: `test@example.com` / `test123`
- Browse products at http://localhost:3000/products
- Add items to cart
- Checkout

## 📝 Features

### Admin Features:
- ✅ View all products
- ✅ Add new products
- ✅ Edit existing products
- ✅ Delete products
- ✅ View orders
- ✅ Update order status
- ✅ View statistics

### User Features:
- ✅ Browse products
- ✅ Search products
- ✅ Filter by category
- ✅ Add to cart
- ✅ Select pickup store
- ✅ Place orders
- ✅ View order history

## 🔧 Troubleshooting

### Database Connection Error
- Make sure PostgreSQL is running: `brew services list` (macOS)
- Check DATABASE_URL in `backend/.env`
- Verify database exists: `psql -l | grep liquorstore`

### Port Already in Use
- Backend (8000): Change with `--port 8001`
- Frontend (3000): Change with `-p 3001`

### Import Errors
- Make sure virtual environment is activated
- Reinstall dependencies if needed

## 📚 API Documentation

Once backend is running:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🎯 Next Steps

1. Set up PostgreSQL database
2. Run seed script to populate test data
3. Start both servers
4. Login and test product management
5. Add more products as needed

Happy coding! 🎉


