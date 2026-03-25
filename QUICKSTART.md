# Quick Start Guide - SocialFish v3.1

## 🚀 Get Running in 5 Minutes

### Step 1: Install (Choose One)

#### Option A: Local
```bash
git clone https://github.com/UndeadSec/SocialFish.git
cd SocialFish
pip install -r requirements.txt
```

#### Option B: Docker
```bash
git clone https://github.com/UndeadSec/SocialFish.git
cd SocialFish
```

---

### Step 2: Configure

```bash
# Copy environment template
cp .env.example .env

# Edit configuration (REQUIRED!)
nano .env
```

**Minimum required settings:**
```ini
ADMIN_USERNAME=your_username_here
ADMIN_PASSWORD=your_strong_password
SECRET_KEY=run_this_command_below
```

**Generate SECRET_KEY:**
```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

---

### Step 3: Start

#### Local:
```bash
python3 SocialFish.py
# OR for production:
gunicorn -c gunicorn.conf.py SocialFish:app
```

#### Docker:
```bash
docker compose up -d
```

---

### Step 4: Login

1. Open browser: `http://localhost:5000/neptune`
2. Enter your credentials from `.env`
3. Start phishing campaign!

---

## 📋 Common Tasks

### Configure Phishing Page
1. Login to admin panel
2. Select "Clone" mode
3. Enter target URL (e.g., `facebook.com`)
4. Set redirect URL
5. Click Configure

### View Captured Credentials
- Dashboard shows all captures automatically
- Click IP for geolocation
- Click entry for full details

### Export Data
- CSV: `http://localhost:5000/export/csv`
- JSON: `http://localhost:5000/export/json`

### Backup Database
- Visit: `http://localhost:5000/backup`
- Downloads complete database

---

## 🔒 Security Essentials

**Before going live:**
1. ✅ Change default credentials
2. ✅ Generate unique SECRET_KEY
3. ✅ Enable HTTPS (production)
4. ✅ Set FLASK_DEBUG=False
5. ✅ Use Gunicorn (not Flask dev server)

---

## 🆘 Troubleshooting

### Can't login?
- Check credentials in `.env`
- Ensure SECRET_KEY is set
- Check logs: `tail -f socialfish.log`

### Port 5000 in use?
Change in `.env`:
```ini
PORT=8080
```

### Clone not working?
- Check target URL is accessible
- Some sites block cloning
- Check `templates/fake/` permissions

---

## 📚 Full Documentation

- **Complete Guide:** [USAGE.md](USAGE.md)
- **Changes:** [CHANGES.md](CHANGES.md)
- **Project Info:** [README.md](README.md)

---

## ⚖️ Legal Reminder

**EDUCATIONAL PURPOSES ONLY**

Always get written permission before testing!

---

**Questions? Check [USAGE.md](USAGE.md) for detailed instructions.**
