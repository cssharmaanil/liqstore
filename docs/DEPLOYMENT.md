# Deployment Guide

This guide covers deploying the Liquor Store application to production.

## Prerequisites

- Python 3.9+
- Node.js 18+
- PostgreSQL database
- Domain name (optional)
- SSL certificate (for HTTPS)

## Backend Deployment

### 1. Environment Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd liqstore/backend
```

2. Create a virtual environment:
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
# Edit .env with your production values
```

**Required environment variables:**
- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: Strong secret key for JWT tokens
- `CORS_ORIGINS`: Allowed frontend origins (comma-separated)

**Optional:**
- `STRIPE_SECRET_KEY`: For payment processing
- `SMTP_*`: For email notifications

### 2. Database Setup

1. Create PostgreSQL database:
```sql
CREATE DATABASE liquorstore;
```

2. Run migrations or schema:
```bash
# Option 1: Using SQLAlchemy (automatic on startup)
# The app will create tables automatically

# Option 2: Using SQL schema
psql -U postgres -d liquorstore -f ../database/schema.sql
```

3. Create an admin user (via API or directly in database):
```python
# Using Python shell
from database import SessionLocal
from models import User, UserRole
from auth import get_password_hash

db = SessionLocal()
admin = User(
    name="Admin",
    email="admin@liquorstore.com",
    hashed_password=get_password_hash("secure_password"),
    date_of_birth=datetime(1990, 1, 1),
    role=UserRole.ADMIN
)
db.add(admin)
db.commit()
```

### 3. Run Backend

**Development:**
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Production (using Gunicorn):**
```bash
pip install gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

**Using systemd service:**
Create `/etc/systemd/system/liquorstore-api.service`:
```ini
[Unit]
Description=Liquor Store API
After=network.target

[Service]
User=www-data
WorkingDirectory=/path/to/liqstore/backend
Environment="PATH=/path/to/venv/bin"
ExecStart=/path/to/venv/bin/gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable liquorstore-api
sudo systemctl start liquorstore-api
```

### 4. Reverse Proxy (Nginx)

Create `/etc/nginx/sites-available/liquorstore-api`:
```nginx
server {
    listen 80;
    server_name api.liquorstore.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Enable and reload:
```bash
sudo ln -s /etc/nginx/sites-available/liquorstore-api /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

## Frontend Deployment

### 1. Environment Setup

1. Navigate to frontend directory:
```bash
cd ../frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create `.env.local`:
```env
NEXT_PUBLIC_API_URL=https://api.liquorstore.com
```

### 2. Build

```bash
npm run build
```

### 3. Run

**Development:**
```bash
npm run dev
```

**Production:**
```bash
npm start
```

**Using PM2:**
```bash
npm install -g pm2
pm2 start npm --name "liquorstore-frontend" -- start
pm2 save
pm2 startup
```

### 4. Deploy to Vercel (Recommended)

1. Install Vercel CLI:
```bash
npm i -g vercel
```

2. Deploy:
```bash
vercel
```

3. Set environment variables in Vercel dashboard:
- `NEXT_PUBLIC_API_URL`: Your backend API URL

### 5. Deploy to Custom Server

1. Build the application:
```bash
npm run build
```

2. Copy files to server:
```bash
scp -r .next public package.json server:/path/to/app
```

3. On server, install and start:
```bash
npm install --production
npm start
```

4. Set up Nginx reverse proxy:
```nginx
server {
    listen 80;
    server_name liquorstore.com;

    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## SSL/HTTPS Setup

### Using Let's Encrypt (Certbot)

1. Install Certbot:
```bash
sudo apt-get update
sudo apt-get install certbot python3-certbot-nginx
```

2. Obtain certificate:
```bash
sudo certbot --nginx -d liquorstore.com -d api.liquorstore.com
```

3. Auto-renewal is set up automatically

## Database Backups

Set up automated backups:

```bash
# Create backup script
cat > /usr/local/bin/backup-liquorstore.sh << EOF
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
pg_dump -U postgres liquorstore > /backups/liquorstore_$DATE.sql
find /backups -name "liquorstore_*.sql" -mtime +7 -delete
EOF

chmod +x /usr/local/bin/backup-liquorstore.sh

# Add to crontab
crontab -e
# Add: 0 2 * * * /usr/local/bin/backup-liquorstore.sh
```

## Monitoring

### Health Checks

- Backend: `GET /health`
- Frontend: Check if server responds

### Logs

**Backend:**
```bash
# Systemd logs
sudo journalctl -u liquorstore-api -f

# Gunicorn logs
tail -f /var/log/liquorstore/api.log
```

**Frontend:**
```bash
# PM2 logs
pm2 logs liquorstore-frontend

# Next.js logs
tail -f .next/server.log
```

## Security Checklist

- [ ] Change default `SECRET_KEY`
- [ ] Use strong database passwords
- [ ] Enable HTTPS/SSL
- [ ] Set up firewall rules
- [ ] Configure CORS properly
- [ ] Set up rate limiting
- [ ] Enable database backups
- [ ] Keep dependencies updated
- [ ] Use environment variables for secrets
- [ ] Set up monitoring and alerts

## Scaling

### Horizontal Scaling

1. **Backend:**
   - Run multiple Gunicorn workers
   - Use load balancer (Nginx, HAProxy)
   - Consider using Redis for session storage

2. **Database:**
   - Set up read replicas
   - Use connection pooling
   - Consider database sharding for large scale

3. **Frontend:**
   - Use CDN for static assets
   - Enable Next.js caching
   - Use edge functions for dynamic content

## Troubleshooting

### Common Issues

1. **Database connection errors:**
   - Check DATABASE_URL format
   - Verify PostgreSQL is running
   - Check firewall rules

2. **CORS errors:**
   - Verify CORS_ORIGINS includes frontend URL
   - Check browser console for specific errors

3. **Authentication issues:**
   - Verify SECRET_KEY is set
   - Check token expiration
   - Ensure tokens are sent in Authorization header

4. **Build errors:**
   - Clear `.next` directory
   - Delete `node_modules` and reinstall
   - Check Node.js version compatibility

