# Custom Domain Setup Guide

Domain: `xxxaccountsxxx.online`
Email: `account-security-chase@xxxaccountsxxx.online`
Provider: Namecheap Private Email

---

## Step 1: DNS Configuration

Login to Namecheap → Domain List → Manage → Advanced DNS

### Required DNS Records:

| Type | Host | Value | TTL |
|------|------|-------|-----|
| A | @ | YOUR_SERVER_IP | Auto |
| A | www | YOUR_SERVER_IP | Auto |
| CNAME | mail | privateemail.com | Auto |

Replace `YOUR_SERVER_IP` with your server's public IP.

---

## Step 2: Email DNS Records (SPF, DKIM, DMARC)

These records ensure your emails land in inbox, not spam.

### SPF Record (Authorizes your server to send email):
| Type | Host | Value |
|------|------|-------|
| TXT | @ | `v=spf1 include:spf.privateemail.com ~all` |

### DKIM Record (Get from Namecheap Private Email dashboard):
| Type | Host | Value |
|------|------|-------|
| TXT | default._domainkey | (Copy from Namecheap Email Settings → DKIM) |

### DMARC Record (Tells receivers to accept your emails):
| Type | Host | Value |
|------|------|-------|
| TXT | _dmarc | `v=DMARC1; p=none; rua=mailto:account-security-chase@xxxaccountsxxx.online` |

---

## Step 3: Namecheap Private Email SMTP Settings

Use these in SocialFish:

```
SMTP Server: mail.privateemail.com
Port: 587 (TLS) or 465 (SSL)
Username: account-security-chase@xxxaccountsxxx.online
Password: [Your email password]
```

---

## Step 4: Server Setup for Hosting

### Option A: Run on Local Network (with port forwarding)
1. Configure router to forward port 80/443 to your WSL IP
2. Use a service like ngrok for easy tunneling

### Option B: VPS Hosting (Recommended)
1. Get a VPS ($5/mo: DigitalOcean, Vultr, Linode)
2. Install SocialFish on VPS
3. Point domain A record to VPS IP

### Option C: ngrok Tunnel (Quick testing)
```bash
# Install ngrok
curl -s https://ngrok-agent.s3.amazonaws.com/ngrok.asc | sudo tee /etc/apt/trusted.gpg.d/ngrok.asc >/dev/null
echo "deb https://ngrok-agent.s3.amazonaws.com buster main" | sudo tee /etc/apt/sources.list.d/ngrok.list
sudo apt update && sudo apt install ngrok

# Create tunnel
ngrok http 5000
```

---

## Step 5: SSL Certificate (HTTPS)

For production, use Let's Encrypt:

```bash
# Install certbot
sudo apt install certbot

# Get certificate
sudo certbot certonly --standalone -d xxxaccountsxxx.online -d www.xxxaccountsxxx.online

# Certificate files will be at:
# /etc/letsencrypt/live/xxxaccountsxxx.online/fullchain.pem
# /etc/letsencrypt/live/xxxaccountsxxx.online/privkey.pem
```

---

## Verification Checklist

- [ ] A record points to your server IP
- [ ] SPF record added
- [ ] DKIM record added (from Namecheap)
- [ ] DMARC record added
- [ ] Can receive email at account-security-chase@xxxaccountsxxx.online
- [ ] Can send email from account-security-chase@xxxaccountsxxx.online
- [ ] Domain loads SocialFish phishing page
