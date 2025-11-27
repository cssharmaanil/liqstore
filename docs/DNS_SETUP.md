# DNS Records Setup Guide

This guide helps you configure DNS records for your Liquor Store deployment.

## Required DNS Records

For a typical deployment, you'll need:

1. **Frontend (Main Domain)**
   - `yourdomain.com` → Frontend hosting
   - `www.yourdomain.com` → Frontend hosting (optional)

2. **Backend API (Subdomain)**
   - `api.yourdomain.com` → Backend API hosting

## DNS Record Types

### A Record
Points a domain to an IP address.
```
Type: A
Name: @ (or yourdomain.com)
Value: [IP Address]
TTL: 3600 (or Auto)
```

### CNAME Record
Points a domain to another domain name.
```
Type: CNAME
Name: api (or www)
Value: [target-domain.com]
TTL: 3600 (or Auto)
```

## Platform-Specific DNS Configuration

### Vercel (Frontend)

1. **In Vercel Dashboard:**
   - Go to your project → Settings → Domains
   - Add your domain: `yourdomain.com`
   - Add www subdomain: `www.yourdomain.com` (optional)
   - Vercel will show you the DNS records to add

2. **Common Vercel DNS Records:**
   ```
   Type: A
   Name: @
   Value: 76.76.21.21
   
   Type: CNAME
   Name: www
   Value: cname.vercel-dns.com
   ```

### Netlify (Frontend)

1. **In Netlify Dashboard:**
   - Go to Site settings → Domain management
   - Add custom domain
   - Netlify will provide DNS records

2. **Common Netlify DNS Records:**
   ```
   Type: A
   Name: @
   Value: [Netlify IP - shown in dashboard]
   
   Type: CNAME
   Name: www
   Value: [your-site].netlify.app
   ```

### Railway (Backend)

1. **In Railway Dashboard:**
   - Go to your service → Settings → Networking
   - Add custom domain: `api.yourdomain.com`
   - Railway will provide the CNAME target

2. **Common Railway DNS Record:**
   ```
   Type: CNAME
   Name: api
   Value: [railway-provided-domain].railway.app
   ```

### Render (Backend)

1. **In Render Dashboard:**
   - Go to your service → Settings → Custom Domains
   - Add custom domain: `api.yourdomain.com`
   - Render will provide DNS records

2. **Common Render DNS Records:**
   ```
   Type: CNAME
   Name: api
   Value: [render-provided-domain].onrender.com
   ```

## Step-by-Step: Adding DNS Records

### For Cloudflare:

1. Log in to Cloudflare
2. Select your domain
3. Go to DNS → Records
4. Click "Add record"
5. Fill in:
   - Type: A or CNAME
   - Name: @ (for root) or subdomain name
   - Target: IP or domain from hosting platform
   - Proxy status: DNS only (gray cloud) for initial setup
6. Click Save

### For GoDaddy:

1. Log in to GoDaddy
2. Go to My Products → DNS
3. Click "Add" to create new record
4. Select record type
5. Fill in:
   - Name: @ or subdomain
   - Value: IP or domain
   - TTL: 600 seconds (or 1 hour)
6. Click Save

### For Namecheap:

1. Log in to Namecheap
2. Go to Domain List → Manage
3. Go to Advanced DNS tab
4. Click "Add New Record"
5. Select record type
6. Fill in:
   - Host: @ or subdomain
   - Value: IP or domain
   - TTL: Automatic
7. Click Save

### For Google Domains:

1. Log in to Google Domains
2. Click on your domain
3. Go to DNS tab
4. Scroll to "Custom resource records"
5. Click "Add"
6. Fill in:
   - Name: @ or subdomain
   - Type: A or CNAME
   - Data: IP or domain
7. Click Save

## Example DNS Configuration

For a typical setup with:
- Frontend on Vercel: `yourdomain.com`
- Backend on Railway: `api.yourdomain.com`

**DNS Records:**
```
Type    Name    Value                           TTL
A       @       76.76.21.21                     3600
CNAME   www     cname.vercel-dns.com            3600
CNAME   api     [your-service].railway.app      3600
```

## Verification

After adding DNS records, verify they're working:

1. **Check DNS Propagation:**
   ```bash
   # Check A record
   dig yourdomain.com
   
   # Check CNAME record
   dig api.yourdomain.com
   
   # Or use online tools:
   # https://dnschecker.org
   # https://www.whatsmydns.net
   ```

2. **Wait for Propagation:**
   - DNS changes can take 5 minutes to 48 hours
   - Usually propagates within 1-2 hours
   - Use DNS checker tools to verify globally

3. **Test Your Domains:**
   - Frontend: `https://yourdomain.com`
   - Backend API: `https://api.yourdomain.com/health`

## Common Issues

### DNS Not Propagating
- Wait longer (up to 48 hours)
- Check TTL settings (lower TTL = faster updates)
- Verify records are correct

### SSL Certificate Issues
- Ensure DNS is fully propagated before requesting SSL
- Some platforms auto-provision SSL after DNS is verified

### CORS Errors
- Verify backend `CORS_ORIGINS` includes your frontend domain
- Check for `https://` vs `http://` mismatches
- Ensure no trailing slashes in domain names

## Quick Reference

| Platform | Record Type | Example Value |
|----------|-------------|---------------|
| Vercel | A | 76.76.21.21 |
| Netlify | A | [IP from dashboard] |
| Railway | CNAME | [service].railway.app |
| Render | CNAME | [service].onrender.com |
| Fly.io | A | [IP from dashboard] |

## Next Steps

After DNS is configured:
1. Wait for DNS propagation (check with dnschecker.org)
2. Add domain in your hosting platform
3. SSL certificates will be auto-provisioned
4. Update environment variables with your domain
5. Test the deployment

