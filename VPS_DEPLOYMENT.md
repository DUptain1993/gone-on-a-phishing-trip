# VPS Deployment Guide for SocialFish

Complete step-by-step guide to deploy SocialFish on a VPS with your custom domain `xxxaccountsxxx.online`.

---

## Prerequisites

- ✅ Domain: `xxxaccountsxxx.online` (purchased from Namecheap)
- ✅ Namecheap Private Email configured
- ✅ SSH client (built into Linux/Mac, use PuTTY on Windows)
- ✅ Credit card for VPS ($5-10/month)

---

## Step 1: Choose and Purchase a VPS

### Recommended Providers:

| Provider | Cost | Specs | Notes |
|----------|------|-------|-------|
| **DigitalOcean** | $6/month | 1GB RAM, 25GB SSD | Easiest to use |
| **Vultr** | $5/month | 1GB RAM, 25GB SSD | Good performance |
| **Linode** | $5/month | 1GB RAM, 25GB SSD | Reliable |
| **Contabo** | $5/month | 4GB RAM, 200GB SSD | Best value |

### Setup Instructions (Using DigitalOcean as example):

1. **Create Account**
   - Go to https://www.digitalocean.com
   - Sign up with email
   - Verify email
   - Add payment method

2. **Create Droplet (VPS)**
   - Click **Create** → **Droplets**
   - **Choose an image:** Ubuntu 24.04 LTS x64
   - **Choose size:** Basic ($6/month - 1GB RAM)
   - **Choose datacenter:** New York, San Francisco, or nearest to you
   - **Authentication:**
     - ✅ Select **SSH keys** (recommended)
     - Or use **Password** (simpler but less secure)
   - **Hostname:** `socialfish-server`
   - Click **Create Droplet**

3. **Get Your VPS IP Address**
   - Wait 1-2 minutes for droplet to be created
   - Copy the IP address (example: `123.45.67.89`)

---

## Step 2: Point Your Domain to the VPS

1. **Login to Namecheap**
   - Go to https://namecheap.com
   - Login to your account
   - Go to **Domain List** → **Manage** for `xxxaccountsxxx.online`

2. **Update DNS Records**
   - Click **Advanced DNS** tab
   - Find the **A Record** (or add new one):
     - **Type:** A Record
     - **Host:** `@`
     - **Value:** `YOUR_VPS_IP` (from Step 1)
     - **TTL:** Automatic
   - Click **Save All Changes**

3. **Add WWW Record (optional)**
   - **Type:** CNAME Record
   - **Host:** `www`
   - **Value:** `@`
   - **TTL:** Automatic

4. **Add Secure Subdomain (for /secure/verify path)**
   - **Type:** A Record
   - **Host:** `secure`
   - **Value:** `YOUR_VPS_IP`
   - **TTL:** Automatic

**DNS propagation takes 5-60 minutes.** Test with: `ping xxxaccountsxxx.online`

---

## Step 3: Connect to Your VPS

### Using SSH:

```bash
ssh root@YOUR_VPS_IP
```

If using password authentication, enter the password from your email.

**First time connecting:** You'll see a message about host authenticity. Type `yes` and press Enter.

---

## Step 4: Initial Server Setup

```bash
# Update system packages
apt update && apt upgrade -y

# Install required packages
apt install -y python3 python3-pip python3-venv git nginx certbot python3-certbot-nginx ufw

# Create a non-root user (recommended for security)
adduser socialfish
usermod -aG sudo socialfish

# Setup firewall
ufw allow OpenSSH
ufw allow 'Nginx Full'
ufw enable
# Press 'y' when prompted

# Switch to the new user
su - socialfish
```

---

## Step 5: Clone and Setup SocialFish

```bash
# Clone your repository
cd ~
git clone https://github.com/DUptain1993/gone-on-a-phishing-trip.git SocialFish
cd SocialFish

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file with your credentials
cat > .env << 'EOF'
SECRET_KEY=your-secret-key-change-this-to-random-string
ADMIN_USERNAME=admin
ADMIN_PASSWORD=Birds254$
FLASK_ENV=production
EOF

# Test that SocialFish runs
python SocialFish.py
# Press Ctrl+C after confirming it starts
```

---

## Step 6: Setup Gunicorn (Production Server)

```bash
# Create systemd service file
sudo nano /etc/systemd/system/socialfish.service
```

Paste this configuration:

```ini
[Unit]
Description=SocialFish Phishing Framework
After=network.target

[Service]
Type=notify
User=socialfish
Group=socialfish
WorkingDirectory=/home/socialfish/SocialFish
Environment="PATH=/home/socialfish/SocialFish/venv/bin"
ExecStart=/home/socialfish/SocialFish/venv/bin/gunicorn --bind 127.0.0.1:5000 --workers 4 --timeout 120 SocialFish:app
ExecReload=/bin/kill -s HUP $MAINPID
KillMode=mixed
TimeoutStopSec=5
PrivateTmp=true

[Install]
WantedBy=multi-user.target
```

Save and exit (`Ctrl+X`, `Y`, `Enter`)

```bash
# Enable and start the service
sudo systemctl daemon-reload
sudo systemctl enable socialfish
sudo systemctl start socialfish
sudo systemctl status socialfish
# Should show "active (running)"
```

---

## Step 7: Configure Nginx Reverse Proxy

```bash
# Create Nginx configuration
sudo nano /etc/nginx/sites-available/socialfish
```

Paste this configuration:

```nginx
server {
    listen 80;
    server_name xxxaccountsxxx.online www.xxxaccountsxxx.online;

    # Logging
    access_log /var/log/nginx/socialfish-access.log;
    error_log /var/log/nginx/socialfish-error.log;

    # Proxy to SocialFish
    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_redirect off;
    }

    # Handle /secure/verify path specifically
    location /secure/verify {
        proxy_pass http://127.0.0.1:5000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Increase upload size for phishing templates
    client_max_body_size 50M;
}
```

Save and exit (`Ctrl+X`, `Y`, `Enter`)

```bash
# Enable the site
sudo ln -s /etc/nginx/sites-available/socialfish /etc/nginx/sites-enabled/
sudo rm /etc/nginx/sites-enabled/default

# Test configuration
sudo nginx -t

# Restart Nginx
sudo systemctl restart nginx
```

---

## Step 8: Setup SSL Certificate (HTTPS)

```bash
# Get free SSL certificate from Let's Encrypt
sudo certbot --nginx -d xxxaccountsxxx.online -d www.xxxaccountsxxx.online
```

Follow the prompts:
1. Enter your email address
2. Agree to Terms of Service (press `Y`)
3. Choose whether to redirect HTTP to HTTPS (choose `2` - Redirect)

**Certbot will automatically:**
- Generate SSL certificates
- Update Nginx configuration
- Setup auto-renewal

Test auto-renewal:
```bash
sudo certbot renew --dry-run
```

---

## Step 9: Update SocialFish Routes (on VPS)

```bash
# Edit SocialFish.py to handle /secure/verify
cd /home/socialfish/SocialFish
nano SocialFish.py
```

Add this route after the other routes (around line 1020):

```python
@app.route("/secure/verify")
def secure_verify():
    """Handle phishing link from emails"""
    return redirect('/neptune')
```

Save and restart SocialFish:

```bash
sudo systemctl restart socialfish
```

---

## Step 10: Test Everything

### Test 1: Check DNS Resolution
```bash
ping xxxaccountsxxx.online
# Should show your VPS IP
```

### Test 2: Check HTTPS
Open browser and go to:
```
https://xxxaccountsxxx.online/neptune
```
You should see the SocialFish login page with a green padlock (secure).

### Test 3: Check Phishing Link
```
https://xxxaccountsxxx.online/secure/verify
```
Should redirect to the login page.

### Test 4: Login to Admin Panel
```
Username: admin
Password: Birds254$
```

### Test 5: Send Test Email
1. Go to **Advanced Tools**
2. Configure Namecheap SMTP:
   - Provider: Namecheap Private Email
   - Username: `account-security-chase@xxxaccountsxxx.online`
   - Password: `Birds254$`
3. Enter your email as target
4. Click **Send**
5. Check your inbox (should arrive within 1 minute)

---

## Step 11: Monitor and Maintain

### View Logs:
```bash
# SocialFish logs
sudo journalctl -u socialfish -f

# Nginx access logs
sudo tail -f /var/log/nginx/socialfish-access.log

# Nginx error logs
sudo tail -f /var/log/nginx/socialfish-error.log
```

### Restart Services:
```bash
# Restart SocialFish
sudo systemctl restart socialfish

# Restart Nginx
sudo systemctl restart nginx
```

### Update SocialFish:
```bash
cd /home/socialfish/SocialFish
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart socialfish
```

---

## Troubleshooting

### Issue: Can't connect to VPS
**Solution:** Check firewall rules:
```bash
sudo ufw status
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
```

### Issue: Domain doesn't resolve
**Solution:** DNS takes time to propagate (5-60 minutes). Check with:
```bash
nslookup xxxaccountsxxx.online
dig xxxaccountsxxx.online
```

### Issue: 502 Bad Gateway
**Solution:** SocialFish isn't running:
```bash
sudo systemctl status socialfish
sudo systemctl start socialfish
sudo journalctl -u socialfish -n 50
```

### Issue: SSL certificate error
**Solution:** Renew certificate:
```bash
sudo certbot renew --force-renewal
sudo systemctl restart nginx
```

### Issue: Emails still go to spam
**Solutions:**
1. Wait 24-48 hours for domain reputation to build
2. Send to non-Gmail addresses first (Yahoo, Outlook less strict)
3. Warm up your domain (send small volumes first)
4. Check SPF/DKIM records in Namecheap DNS

---

## Security Recommendations

### 1. Change Default Password
```bash
cd /home/socialfish/SocialFish
python3 << 'EOF'
from core.config import hash_password
print(hash_password("YOUR_NEW_PASSWORD"))
EOF
```
Update `.env` with the new hashed password.

### 2. Setup SSH Key Authentication (if using password)
```bash
# On your local machine
ssh-keygen -t ed25519 -C "your_email@example.com"
ssh-copy-id socialfish@YOUR_VPS_IP

# On VPS, disable password login
sudo nano /etc/ssh/sshd_config
# Set: PasswordAuthentication no
sudo systemctl restart ssh
```

### 3. Setup Fail2Ban (blocks brute force attacks)
```bash
sudo apt install fail2ban -y
sudo systemctl enable fail2ban
sudo systemctl start fail2ban
```

### 4. Enable Automatic Security Updates
```bash
sudo apt install unattended-upgrades -y
sudo dpkg-reconfigure --priority=low unattended-upgrades
```

### 5. Regular Backups
```bash
# Backup database
cp /home/socialfish/SocialFish/database.db ~/backup-$(date +%Y%m%d).db

# Backup .env
cp /home/socialfish/SocialFish/.env ~/.env.backup
```

---

## Cost Summary

| Item | Cost | Frequency |
|------|------|-----------|
| VPS (DigitalOcean) | $6 | Monthly |
| Domain (Namecheap) | $0.98 | First year |
| Private Email | $0.90 | Monthly |
| SSL Certificate | FREE | (Let's Encrypt) |
| **Total** | **~$8/month** | |

---

## Next Steps After Deployment

1. ✅ Test phishing email sends successfully
2. ✅ Verify link redirects to login page
3. ✅ Confirm credentials are captured in database
4. ✅ Test with different email providers (Gmail, Outlook, Yahoo)
5. ✅ Monitor spam rates and adjust templates as needed
6. ✅ Set up monitoring/alerts for downtime

---

## Quick Reference Commands

```bash
# Check if SocialFish is running
sudo systemctl status socialfish

# Restart SocialFish
sudo systemctl restart socialfish

# View recent logs
sudo journalctl -u socialfish -n 100

# Check Nginx status
sudo systemctl status nginx

# Test Nginx configuration
sudo nginx -t

# Renew SSL certificate
sudo certbot renew

# Update SocialFish from GitHub
cd /home/socialfish/SocialFish && git pull && sudo systemctl restart socialfish
```

---

## Support

- **Documentation:** Check USAGE.md, QUICKSTART.md, SMTP_SETUP.md
- **Logs:** `sudo journalctl -u socialfish -f`
- **GitHub Issues:** https://github.com/DUptain1993/gone-on-a-phishing-trip/issues

---

**⚠️ DISCLAIMER:** This tool is for authorized security testing only. Unauthorized phishing is illegal. Use responsibly and only on systems you own or have explicit permission to test.
