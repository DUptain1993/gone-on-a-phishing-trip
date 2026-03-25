# SocialFish Usage Guide

## Table of Contents
- [Overview](#overview)
- [Installation](#installation)
- [Configuration](#configuration)
- [Starting the Application](#starting-the-application)
- [Admin Panel Access](#admin-panel-access)
- [Features & Usage](#features--usage)
- [API Documentation](#api-documentation)
- [Docker Deployment](#docker-deployment)
- [Production Deployment](#production-deployment)
- [Security Best Practices](#security-best-practices)
- [Troubleshooting](#troubleshooting)

---

## Overview

**SocialFish v3.1** is an advanced phishing simulation and testing framework designed for security professionals and penetration testers. It provides a comprehensive platform for:

- Creating realistic phishing campaigns
- Cloning legitimate websites
- Capturing and analyzing credentials
- Generating detailed reports
- API integration for automation

⚠️ **EDUCATIONAL PURPOSES ONLY** - This tool must only be used for authorized security testing and training.

---

## Installation

### Prerequisites
- Python 3.12+ (recommended) or Python 3.8+
- pip (Python package manager)
- Git
- Optional: Docker & Docker Compose

### Method 1: Local Installation

```bash
# Clone the repository
git clone https://github.com/UndeadSec/SocialFish.git
cd SocialFish

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env

# Edit .env with your configuration
nano .env  # or your preferred editor
```

### Method 2: Docker Installation

```bash
# Clone the repository
git clone https://github.com/UndeadSec/SocialFish.git
cd SocialFish

# Copy environment template
cp .env.example .env

# Edit .env with your configuration
nano .env

# Build and run with Docker Compose
docker compose up -d
```

---

## Configuration

### Environment Variables

SocialFish uses a `.env` file for configuration. Copy `.env.example` to `.env` and customize:

```bash
cp .env.example .env
```

#### Essential Settings

```ini
# Admin Credentials - CHANGE THESE IMMEDIATELY!
ADMIN_USERNAME=admin
ADMIN_PASSWORD=changeme_to_strong_password

# Secret Key - Generate a random string
SECRET_KEY=your-very-long-random-secret-key-here

# Server Configuration
HOST=0.0.0.0
PORT=5000
FLASK_ENV=production
FLASK_DEBUG=False
```

#### Security Settings

```ini
# Rate Limiting (Recommended: Keep enabled)
RATELIMIT_ENABLED=True
RATELIMIT_DEFAULT=200 per day;50 per hour

# Logging
LOG_LEVEL=INFO
LOG_FILE=socialfish.log
```

#### Optional: SSL/TLS Configuration

For HTTPS support (recommended for production):

```ini
SSL_CERT=/path/to/your/certificate.crt
SSL_KEY=/path/to/your/private.key
```

#### Email Configuration (for phishing campaigns)

```ini
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
DEFAULT_SENDER_EMAIL=your-email@example.com
```

### Generate Secure Secret Key

Generate a strong secret key using Python:

```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

Copy the output and set it as `SECRET_KEY` in your `.env` file.

---

## Starting the Application

### Development Mode (Testing Only)

**⚠️ NOT for production use!**

```bash
python3 SocialFish.py
```

The application will start on `http://0.0.0.0:5000`

### Production Mode (Recommended)

Using Gunicorn WSGI server:

```bash
gunicorn -c gunicorn.conf.py SocialFish:app
```

Or with custom settings:

```bash
gunicorn --bind 0.0.0.0:5000 \
         --workers 4 \
         --timeout 120 \
         --access-logfile - \
         --error-logfile - \
         SocialFish:app
```

### Docker Deployment

```bash
# Start containers
docker compose up -d

# View logs
docker compose logs -f

# Stop containers
docker compose down
```

---

## Admin Panel Access

### Login

1. Navigate to: `http://your-server:5000/neptune`
2. Enter your admin credentials (from `.env` file)
3. You'll be redirected to the main dashboard at `/creds`

**Default URL:** The `/neptune` path is intentionally obscure to prevent unauthorized access.

### Dashboard Overview

After logging in, you'll see:
- **Total Attacks**: Number of phishing campaigns configured
- **Total Clicks**: Visitors who viewed your phishing page
- **Captured Credentials**: Successfully captured login attempts
- **Not Picked Up**: Visitors who didn't submit credentials
- **API Token**: For mobile app and API integration

---

## Features & Usage

### 1. Configure Phishing Campaign

#### Clone Mode (Clone existing website)

1. **Navigate to Dashboard** (`/creds`)
2. **Configure Campaign:**
   - **Status:** Select "Clone"
   - **Target URL:** Enter the website to clone (e.g., `https://facebook.com`)
   - **Redirect URL:** Where to redirect after credential capture
   - **BeEF Integration:** (Optional) Enter BeEF hook URL if using Browser Exploitation Framework

3. **Submit Configuration**

The system will:
- Clone the target website
- Inject credential capture code
- Serve the cloned page at `http://your-server:5000/`

#### Custom Mode (Use pre-made templates)

1. **Select "Custom" status**
2. **Set Redirect URL**
3. Place your custom HTML template in `templates/custom.html`

### 2. View Captured Credentials

From the dashboard:
- View all captured credentials in real-time
- See details: Browser, OS, IP address, timestamp
- Click on any entry to view full credential details

### 3. Export Data

Export captured credentials for analysis:

- **CSV Export:** `http://your-server:5000/export/csv`
- **JSON Export:** `http://your-server:5000/export/json`

### 4. IP Tracking & Analysis

For any captured credential:

1. **Click on the IP address**
2. **View Geolocation:**
   - Country, Region, City
   - ISP information
   - Coordinates

3. **Network Scanning:**
   - Port scanning with Nmap
   - Service detection
   - Security assessment

### 5. Email Phishing Campaigns

**Navigate to:** `/mail`

1. **Configure SMTP Settings:**
   - Email address
   - SMTP server (e.g., smtp.gmail.com)
   - Port (587 for TLS, 465 for SSL)

2. **Compose Phishing Email:**
   - Subject line
   - Email body
   - Recipient address

3. **Include Phishing Link:**
   ```
   Please verify your account: http://your-server:5000/
   ```

### 6. Report Generation

**Navigate to:** `/report`

Generate professional PDF reports:

1. **Select Parameters:**
   - Target URL filter
   - Professional name
   - Company name
   - Date range

2. **Generate Report**

Reports include:
- Campaign summary
- Captured credentials statistics
- Success rate analysis
- Recommendations

### 7. Backup Database

**Navigate to:** `/backup`

- Downloads a complete backup of the SQLite database
- Includes all captured credentials and configuration
- Filename format: `database_backup_YYYY-MM-DD.db`

---

## API Documentation

SocialFish provides a RESTful API for automation and integration.

### Authentication

All API endpoints require an API key (token) found on the dashboard.

**Endpoint Format:** `/api/endpoint/<api_key>`

### Available Endpoints

#### 1. Check API Key

```http
GET /api/checkKey/<key>
```

**Response:**
```json
{
  "status": "ok"
}
```

#### 2. Get Statistics

```http
GET /api/statistics/<key>
```

**Response:**
```json
{
  "status": "ok",
  "attacks": 5,
  "clicks": 123,
  "countCreds": 45,
  "countNotPickedUp": 78
}
```

#### 3. Get All Credentials (JSON)

```http
GET /api/getJson/<key>
```

**Response:**
```json
[
  {
    "id": 1,
    "url": "Custom",
    "post": "{'username': 'test', 'password': 'test123'}",
    "date": "03-23-2026",
    "browser": "chrome",
    "version": "120.0",
    "os": "linux",
    "ip": "192.168.1.100"
  }
]
```

#### 4. Configure Campaign (POST)

```http
POST /api/configure
Content-Type: application/json

{
  "key": "your-api-key",
  "sta": "clone",
  "url": "https://facebook.com",
  "red": "https://facebook.com",
  "beef": ""
}
```

#### 5. Send Phishing Email (POST)

```http
POST /api/mail
Content-Type: application/json

{
  "key": "your-api-key",
  "subject": "Verify Your Account",
  "email": "sender@example.com",
  "password": "sender_password",
  "recipient": "target@example.com",
  "body": "Please verify: http://phishing-site",
  "smtp": "smtp.gmail.com",
  "port": "587"
}
```

#### 6. Trace IP Address

```http
GET /api/trace/<key>/<ip_address>
```

#### 7. Scan IP Address (Nmap)

```http
GET /api/scansf/<key>/<ip_address>
```

### Rate Limits

API endpoints are rate-limited:
- **Authentication:** 50/minute
- **Statistics:** 30/minute
- **Data retrieval:** 20/minute
- **Configuration:** 10/minute
- **Email sending:** 5/minute

---

## Docker Deployment

### Basic Usage

```bash
# Start services
docker compose up -d

# View logs
docker compose logs -f social-fish

# Stop services
docker compose down

# Rebuild after changes
docker compose up -d --build
```

### Persistent Data

The Docker setup automatically persists:
- Database: `./database.db`
- Logs: `./socialfish.log`
- Cloned sites: `./templates/fake/`

### Environment Variables in Docker

Edit `.env` before starting containers:

```bash
# Edit configuration
nano .env

# Restart containers to apply changes
docker compose down
docker compose up -d
```

---

## Production Deployment

### Using Gunicorn

The recommended production setup:

```bash
# Install Gunicorn (included in requirements.txt)
pip install gunicorn

# Start with configuration file
gunicorn -c gunicorn.conf.py SocialFish:app
```

### Systemd Service (Linux)

Create `/etc/systemd/system/socialfish.service`:

```ini
[Unit]
Description=SocialFish Phishing Framework
After=network.target

[Service]
Type=notify
User=www-data
Group=www-data
WorkingDirectory=/opt/socialfish
Environment="PATH=/opt/socialfish/venv/bin"
ExecStart=/opt/socialfish/venv/bin/gunicorn -c gunicorn.conf.py SocialFish:app
ExecReload=/bin/kill -s HUP $MAINPID
KillMode=mixed
TimeoutStopSec=5
PrivateTmp=true

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl daemon-reload
sudo systemctl enable socialfish
sudo systemctl start socialfish
sudo systemctl status socialfish
```

### Reverse Proxy (Nginx)

Create `/etc/nginx/sites-available/socialfish`:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Enable and test:

```bash
sudo ln -s /etc/nginx/sites-available/socialfish /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### SSL/TLS with Let's Encrypt

```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx

# Get certificate
sudo certbot --nginx -d your-domain.com

# Auto-renewal is configured automatically
```

---

## Security Best Practices

### 1. Change Default Credentials

**IMMEDIATELY** change the default admin credentials in `.env`:

```ini
ADMIN_USERNAME=your_unique_username
ADMIN_PASSWORD=strong_random_password_here
```

### 2. Use Strong Secret Key

Generate and set a cryptographically secure secret key:

```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

### 3. Enable HTTPS

Always use HTTPS in production:
- Use SSL certificates (Let's Encrypt recommended)
- Set `SESSION_COOKIE_SECURE=True` in config

### 4. Firewall Configuration

Restrict access to admin panel:

```bash
# Allow only from specific IP
sudo ufw allow from 203.0.113.0/24 to any port 5000

# Or use Nginx IP whitelist
```

### 5. Regular Backups

Schedule automatic database backups:

```bash
# Cron job for daily backups
0 2 * * * cp /opt/socialfish/database.db /opt/socialfish/backups/db_$(date +\%Y\%m\%d).db
```

### 6. Monitor Logs

Regularly check logs for suspicious activity:

```bash
tail -f socialfish.log
```

### 7. Rate Limiting

Keep rate limiting enabled to prevent abuse:

```ini
RATELIMIT_ENABLED=True
```

### 8. Revoke API Tokens

Periodically revoke and regenerate API tokens:
- Dashboard → Revoke Token button

### 9. Legal Compliance

- ✅ **Obtain written authorization** before testing
- ✅ **Document scope of testing**
- ✅ **Inform stakeholders**
- ❌ **Never test unauthorized systems**

---

## Troubleshooting

### Application Won't Start

**Check Python version:**
```bash
python3 --version  # Should be 3.8+
```

**Check dependencies:**
```bash
pip install -r requirements.txt
```

**Check .env file:**
```bash
# Ensure .env exists and is properly configured
cat .env
```

### Database Errors

**Reset database:**
```bash
# Backup first!
cp database.db database.db.backup

# Remove and let it reinitialize
rm database.db
python3 SocialFish.py
```

### Port Already in Use

**Change port in .env:**
```ini
PORT=8080
```

**Or kill existing process:**
```bash
# Find process
sudo lsof -i :5000

# Kill it
sudo kill -9 <PID>
```

### Clone Not Working

**Check target URL:**
- Ensure URL is accessible
- Some sites block cloning (anti-scraping)
- Use HTTPS URLs when possible

**Check permissions:**
```bash
# Ensure templates/fake directory is writable
chmod 755 templates/fake
```

### Login Issues

**Reset admin password:**
```bash
# Edit .env and change ADMIN_PASSWORD
# Restart application
```

**Check secret key:**
- Ensure SECRET_KEY is set in .env
- Don't change SECRET_KEY after users log in (invalidates sessions)

### Docker Issues

**View container logs:**
```bash
docker compose logs -f
```

**Rebuild containers:**
```bash
docker compose down
docker compose up -d --build
```

**Check .env file:**
```bash
# Must exist before docker compose up
ls -la .env
```

### Logs Not Created

**Check permissions:**
```bash
touch socialfish.log
chmod 644 socialfish.log
```

**Check LOG_FILE in .env:**
```ini
LOG_FILE=socialfish.log
```

---

## Advanced Features

### Custom Templates

Create custom phishing pages:

1. **Create HTML file:** `templates/custom.html`
2. **Form must POST to `/login`:**
```html
<form method="POST" action="/login">
    <input type="text" name="username">
    <input type="password" name="password">
    <button type="submit">Login</button>
</form>
```

### BeEF Integration

Browser Exploitation Framework integration:

1. **Install BeEF**
2. **Get hook URL:** `http://beef-server:3000/hook.js`
3. **Configure in SocialFish:**
   - Enter BeEF hook URL during campaign configuration
   - Cloned pages will automatically inject BeEF hook

### Multi-User Management

Add professionals and companies for organized campaigns:

- **Professionals:** `/professionals`
- **Companies:** `/companies`

These are used for:
- Report generation
- Campaign organization
- Client management

---

## Support & Resources

### Documentation
- Official Wiki: https://github.com/UndeadSec/SocialFish/wiki
- Issue Tracker: https://github.com/UndeadSec/SocialFish/issues

### Community
- Telegram: t.me/UndeadSec
- YouTube: youtube.com/c/UndeadSec

### Security Vulnerabilities
Report security issues privately to the maintainers.

---

## Legal Disclaimer

**TO BE USED FOR EDUCATIONAL PURPOSES ONLY**

The use of SocialFish is **COMPLETE RESPONSIBILITY** of the END-USER. Developers assume **NO LIABILITY** and are **NOT RESPONSIBLE** for any misuse or damage caused by this program.

SocialFish is designed for:
- ✅ Security training and awareness
- ✅ Authorized penetration testing
- ✅ Red team exercises with permission
- ✅ Educational demonstrations

SocialFish must NOT be used for:
- ❌ Unauthorized phishing attacks
- ❌ Identity theft or fraud
- ❌ Harassment or intimidation
- ❌ Any illegal activities

**Always obtain explicit written permission before conducting security testing.**

---

**Version:** 3.1  
**Last Updated:** March 2026  
**Maintainers:** UndeadSec Team
