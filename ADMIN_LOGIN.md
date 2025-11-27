# Admin Login Instructions

## ✅ Database is Now Set Up!

The database has been seeded with test data including:
- Admin user account
- Test user account  
- 3 stores
- 16 products

## 🔐 Admin Login Credentials

**Email:** `admin@liquorstore.com`  
**Password:** `admin123`

## 🚀 How to Test Admin Login

### Step 1: Open the Login Page
Go to: **http://localhost:3000/auth/login**

### Step 2: Enter Credentials
- **Email:** `admin@liquorstore.com`
- **Password:** `admin123`

### Step 3: Click "Login"
You'll be redirected to the admin dashboard.

### Step 4: Access Admin Features
Once logged in, you can:
- View Admin Dashboard: http://localhost:3000/admin
- Manage Products: http://localhost:3000/admin/products
- Manage Orders: http://localhost:3000/admin/orders

## 📋 What You Can Do as Admin

1. **View Statistics**
   - Total products
   - Total orders
   - Total revenue
   - Pending orders

2. **Manage Products**
   - Add new products
   - Edit existing products
   - Delete products
   - View all products

3. **Manage Orders**
   - View all orders
   - Update order status
   - See customer information

## 🧪 Test User Account

You can also test as a regular user:
- **Email:** `test@example.com`
- **Password:** `test123`

This account can:
- Browse products
- Add to cart
- Place orders
- View order history

## 🔧 Troubleshooting

If login fails:
1. Make sure backend is running: http://localhost:8000/health
2. Check browser console for errors
3. Verify database connection in backend logs
4. Try clearing browser cache/localStorage

## 📝 Notes

- Admin account was created by the seed script
- Password is hashed using bcrypt
- Admin role has full access to all features
- You can create more admin users through the database or registration (then update role)


