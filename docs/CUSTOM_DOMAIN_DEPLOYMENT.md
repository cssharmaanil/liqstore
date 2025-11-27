# Custom Domain Deployment Guide

This guide helps you deploy the Liquor Store application to your own domain.

## Prerequisites

- Your own domain name (e.g., `yourdomain.com`)
- DNS access to configure records
- A hosting platform (Vercel, Netlify, Railway, Render, or your own VPS)

## Deployment Architecture

### Recommended Setup:

1. **Frontend**: Deploy to Vercel/Netlify with custom domain
   - Main domain: `https://yourdomain.com`
   
2. **Backend API**: Deploy to Railway/Render/Fly.io with subdomain
   - API subdomain: `https://api.yourdomain.com`

3. **Database**: Managed PostgreSQL (Railway, Render, Supabase, or Neon)

## Step 1: Configure DNS Records

In your domain's DNS settings, add the following records:

### For Frontend (Vercel/Netlify):
```
Type: A or CNAME
Name: @ (or yourdomain.com)
Value: [Platform's IP or CNAME]
```

### For Backend API:
```
Type: A or CNAME
Name: api (or api.yourdomain.com)
Value: [Backend platform's IP or CNAME]
```

**Example DNS Configuration:**
- `yourdomain.com` → Frontend (Vercel/Netlify)
- `api.yourdomain.com` → Backend API (Railway/Render)

## Step 2: Backend Deployment

### Option A: Railway (Recommended)

1. Go to [railway.app](https://railway.app) and sign up
2. Create a new project
3. Add PostgreSQL service
4. Add Python service from GitHub repo
5. Set root directory to `backend`
6. Configure environment variables (see below)
7. Add custom domain: `api.yourdomain.com`

### Option B: Render

1. Go to [render.com](https://render.com) and sign up
2. Create a new Web Service
3. Connect your GitHub repository
4. Set root directory to `backend`
5. Configure environment variables
6. Add custom domain: `api.yourdomain.com`

### Backend Environment Variables

Create `.env` file or set in platform dashboard:

```env
DATABASE_URL=postgresql://user:password@host:5432/dbname
SECRET_KEY=your-very-secret-key-change-this-in-production-min-32-chars
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

**Important**: Replace `yourdomain.com` with your actual domain.

## Step 3: Frontend Deployment

### Option A: Vercel (Recommended for Next.js)

1. Go to [vercel.com](https://vercel.com) and sign up
2. Import your GitHub repository
3. Set root directory to `frontend`
4. Configure environment variables:
   - `NEXT_PUBLIC_API_URL=https://api.yourdomain.com`
5. Add custom domain: `yourdomain.com` and `www.yourdomain.com`
6. Vercel will automatically configure SSL

### Option B: Netlify

1. Go to [netlify.com](https://netlify.com) and sign up
2. Import your GitHub repository
3. Set build command: `cd frontend && npm run build`
4. Set publish directory: `frontend/.next`
5. Configure environment variables:
   - `NEXT_PUBLIC_API_URL=https://api.yourdomain.com`
6. Add custom domain in site settings

### Frontend Environment Variables

Create `frontend/.env.production` or set in platform dashboard:

```env
NEXT_PUBLIC_API_URL=https://api.yourdomain.com
```

## Step 4: SSL/HTTPS Setup

### Automatic (Platforms):
- **Vercel/Netlify**: SSL is automatic with custom domains
- **Railway/Render**: SSL is automatic with custom domains

### Manual (VPS):
If using your own VPS, use Let's Encrypt:

```bash
sudo apt-get update
sudo apt-get install certbot python3-certbot-nginx

# For frontend
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com

# For backend API
sudo certbot --nginx -d api.yourdomain.com
```

## Step 5: Update Next.js Config for Custom Domain

The `next.config.js` already supports custom domains with the remote patterns configuration.

## Step 6: Verify Deployment

1. **Frontend**: Visit `https://yourdomain.com`
2. **Backend API**: Visit `https://api.yourdomain.com/docs` (Swagger UI)
3. **Health Check**: `https://api.yourdomain.com/health`

## Step 7: Database Setup

### Using Railway/Render PostgreSQL:

1. Create PostgreSQL service
2. Copy the connection string
3. Add to backend environment variables as `DATABASE_URL`
4. Run migrations or seed data:

```bash
# Connect to your backend service
# Run the seed script
python seed_data.py
```

## Environment Variables Summary

### Backend (.env):
```env
DATABASE_URL=postgresql://user:pass@host:5432/db
SECRET_KEY=your-secret-key-min-32-characters
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

### Frontend (.env.production):
```env
NEXT_PUBLIC_API_URL=https://api.yourdomain.com
```

## Troubleshooting

### CORS Errors
- Verify `CORS_ORIGINS` includes your frontend domain
- Check for trailing slashes
- Ensure HTTPS is used (not HTTP)

### DNS Issues
- Wait 24-48 hours for DNS propagation
- Use `dig yourdomain.com` to check DNS records
- Verify A/CNAME records are correct

### SSL Certificate Issues
- Ensure DNS is properly configured before requesting SSL
- Check that ports 80 and 443 are open
- Verify domain ownership

## Security Checklist

- [ ] Use strong `SECRET_KEY` (32+ characters)
- [ ] Enable HTTPS for all domains
- [ ] Configure CORS to only allow your domain
- [ ] Use environment variables for all secrets
- [ ] Set up database backups
- [ ] Enable rate limiting (if available)
- [ ] Keep dependencies updated

## Next Steps

1. Set up monitoring (Sentry, LogRocket, etc.)
2. Configure email service (SendGrid, Mailgun, etc.)
3. Set up Stripe for payments
4. Configure CDN for static assets
5. Set up automated backups

## Support

For platform-specific help:
- Vercel: https://vercel.com/docs
- Railway: https://docs.railway.app
- Render: https://render.com/docs
- Netlify: https://docs.netlify.com

