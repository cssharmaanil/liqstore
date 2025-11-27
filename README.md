# Liquor Store E-Commerce Platform

A full-stack e-commerce platform for liquor stores built with Next.js and FastAPI.

## Features

- 🛍️ Product browsing and search
- 🛒 Shopping cart functionality
- 👤 User authentication and registration
- 📦 Order management
- 🏪 Multi-store pickup selection
- 🔐 Age verification (21+)
- 👨‍💼 Admin dashboard
- 💳 Payment processing (Stripe integration)
- 📧 Email notifications

## Tech Stack

### Frontend
- **Next.js 14** - React framework
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling

### Backend
- **FastAPI** - Python web framework
- **SQLAlchemy** - ORM
- **PostgreSQL** - Database
- **JWT** - Authentication
- **Pydantic** - Data validation

## Project Structure

```
liquor-store/
├── frontend/          # Next.js frontend application
├── backend/           # FastAPI backend application
├── database/          # Database schema and migrations
└── docs/             # Documentation
```

## Getting Started

### Prerequisites

- Python 3.9+
- Node.js 18+
- PostgreSQL 12+

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your database credentials
```

5. Set up database:
```bash
# Create PostgreSQL database
createdb liquorstore

# Run schema
psql -U postgres -d liquorstore -f ../database/schema.sql
```

6. Run the server:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create `.env.local`:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

4. Run development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## API Documentation

Once the backend is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

For detailed API documentation, see [docs/API.md](docs/API.md)

## Deployment

For deployment instructions, see [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)

## License

MIT

