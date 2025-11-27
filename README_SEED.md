# Seed Data Instructions

## How to Add Test Data

### 1. Make sure database is set up
```bash
# Create database (if not exists)
createdb liquorstore

# Or using psql
psql postgres
CREATE DATABASE liquorstore;
\q
```

### 2. Update database connection in .env
Edit `backend/.env`:
```env
DATABASE_URL=postgresql://your_username:your_password@localhost:5432/liquorstore
```

### 3. Run the seed script
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
python seed_data.py
```

## What Gets Created

### Users:
- **Admin User:**
  - Email: `admin@liquorstore.com`
  - Password: `admin123`
  - Role: Admin (can manage products/orders)

- **Test User:**
  - Email: `test@example.com`
  - Password: `test123`
  - Role: User (regular customer)

### Stores (3 locations):
- Downtown Store - Galleria, TX
- Westside Store - Houston, TX
- Northside Store - Dallas, TX

### Products (16 items):
- **Whiskey:** 2 products
- **Wine:** 3 products
- **Beer:** 3 products
- **Vodka:** 2 products
- **Rum:** 2 products
- **Tequila:** 2 products
- **Gifts:** 2 products

All products include:
- Name, description, price
- Category classification
- Stock status
- Alcohol content and volume (where applicable)
- Image URLs

## Testing the Application

1. **Login as Admin:**
   - Go to http://localhost:3000/auth/login
   - Email: `admin@liquorstore.com`
   - Password: `admin123`
   - Access admin dashboard at http://localhost:3000/admin

2. **Login as User:**
   - Go to http://localhost:3000/auth/login
   - Email: `test@example.com`
   - Password: `test123`
   - Browse products and add to cart

3. **Add More Products:**
   - Login as admin
   - Go to Admin → Manage Products
   - Click "Add New Product"
   - Fill in the form and save

4. **Edit Products:**
   - Login as admin
   - Go to Admin → Manage Products
   - Click "Edit" on any product
   - Update information and save

## Notes

- The seed script is idempotent - you can run it multiple times safely
- It won't create duplicates if data already exists
- All passwords are hashed using bcrypt
- Products have placeholder image URLs (you can update these)


