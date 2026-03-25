# SMTP Setup Guide for SocialFish

This guide covers setting up SMTP providers for the email spoofing features in SocialFish.

---

## Top 5 Free SMTP Providers

| Rank | Provider | Free Tier | Spoofing Level | Best For |
|------|----------|-----------|----------------|----------|
| 1 | **Brevo (Sendinblue)** | 300 emails/day | Display name | High volume, reliable |
| 2 | **SMTP2GO** | 1,000 emails/month | Display name | Getting started |
| 3 | **Mailjet** | 200 emails/day | Display name | EU compliance |
| 4 | **SendGrid** | 100 emails/day | Display name | API integration |
| 5 | **Gmail** | 500 emails/day | Display name only | Testing |

> **Note:** For full From address spoofing, you need a self-hosted mail server (see bottom of guide).

---

## 1. Brevo (Sendinblue) - RECOMMENDED

**Free Tier:** 300 emails/day (unlimited contacts)

### Setup Steps:

1. **Create Account**
   - Go to [https://brevo.com](https://brevo.com)
   - Sign up with email
   - Verify your email address

2. **Get SMTP Credentials**
   - Login to dashboard
   - Go to **Settings** → **SMTP & API**
   - Click **Generate a new SMTP key**
   - Save your credentials:
     ```
     SMTP Server: smtp-relay.brevo.com
     Port: 587
     Login: your-email@example.com
     Password: xsmtpsib-YOUR_API_KEY_HERE
     ```

3. **Configure in SocialFish**
   - Go to Advanced Tools
   - Select **Brevo** from SMTP Provider dropdown
   - Enter your email and SMTP key
   - Host/Port auto-fills

### Brevo Pros:
- ✅ Generous 300/day limit
- ✅ Good deliverability
- ✅ No credit card required
- ✅ Real-time analytics

### Brevo Cons:
- ❌ Brevo branding in free tier
- ❌ Strict anti-spam policies

---

## 2. SMTP2GO

**Free Tier:** 1,000 emails/month

### Setup Steps:

1. **Create Account**
   - Go to [https://www.smtp2go.com](https://www.smtp2go.com)
   - Click "Try SMTP2GO Free"
   - Complete registration

2. **Get SMTP Credentials**
   - Dashboard → **Settings** → **Users**
   - Click **Add SMTP User**
   - Create username/password
   - Credentials:
     ```
     SMTP Server: mail.smtp2go.com
     Port: 587 (or 2525)
     Login: [your SMTP username]
     Password: [your SMTP password]
     ```

3. **Configure in SocialFish**
   - Select **SMTP2GO** from dropdown
   - Enter credentials
   - Host: `mail.smtp2go.com`, Port: `587`

### SMTP2GO Pros:
- ✅ Easy setup
- ✅ Good documentation
- ✅ Detailed reporting

### SMTP2GO Cons:
- ❌ Lower monthly limit (1000)
- ❌ Requires domain verification for best results

---

## 3. Mailjet

**Free Tier:** 200 emails/day (6,000/month)

### Setup Steps:

1. **Create Account**
   - Go to [https://www.mailjet.com](https://www.mailjet.com)
   - Sign up for free account

2. **Get SMTP Credentials**
   - Go to **Account Settings** → **SMTP and SEND API Settings**
   - Your credentials:
     ```
     SMTP Server: in-v3.mailjet.com
     Port: 587
     Username: [API Key]
     Password: [Secret Key]
     ```

3. **Configure in SocialFish**
   - Select **Custom SMTP**
   - Host: `in-v3.mailjet.com`
   - Port: `587`
   - Enter API Key as username, Secret Key as password

### Mailjet Pros:
- ✅ GDPR compliant (EU-based)
- ✅ Good API
- ✅ Template editor

### Mailjet Cons:
- ❌ Daily limit lower than Brevo
- ❌ Requires sender verification

---

## 4. SendGrid

**Free Tier:** 100 emails/day

### Setup Steps:

1. **Create Account**
   - Go to [https://sendgrid.com](https://sendgrid.com)
   - Sign up (requires phone verification)

2. **Create API Key**
   - Dashboard → **Settings** → **API Keys**
   - Click **Create API Key**
   - Select "Full Access" or "Restricted Access" with Mail Send
   - Copy the API key (shown only once!)

3. **SMTP Credentials**
   ```
   SMTP Server: smtp.sendgrid.net
   Port: 587
   Username: apikey (literally the word "apikey")
   Password: [your API key]
   ```

4. **Configure in SocialFish**
   - Select **SendGrid** from dropdown
   - Username: `apikey`
   - Password: [your actual API key]

### SendGrid Pros:
- ✅ Excellent deliverability
- ✅ Powerful API
- ✅ Detailed analytics

### SendGrid Cons:
- ❌ Lowest free limit (100/day)
- ❌ Strict verification process
- ❌ May require business verification

---

## 5. Gmail

**Free Tier:** 500 emails/day (with App Password)

### Setup Steps:

1. **Enable 2-Factor Authentication**
   - Go to [https://myaccount.google.com/security](https://myaccount.google.com/security)
   - Enable 2-Step Verification

2. **Create App Password**
   - Go to [https://myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords)
   - Select app: "Mail"
   - Select device: "Other" → name it "SocialFish"
   - Click **Generate**
   - Copy the 16-character password

3. **SMTP Credentials**
   ```
   SMTP Server: smtp.gmail.com
   Port: 587
   Username: your-email@gmail.com
   Password: [16-char app password]
   ```

4. **Configure in SocialFish**
   - Select **Gmail** from dropdown
   - Enter your Gmail and App Password

### Gmail Pros:
- ✅ No signup needed (use existing account)
- ✅ High deliverability to Gmail users
- ✅ Free with Google account

### Gmail Cons:
- ❌ Shows your Gmail address (no From spoofing)
- ❌ Google may flag suspicious activity
- ❌ Account could be suspended

---

## Advanced: Self-Hosted SMTP (Full Spoofing)

For **full From address spoofing** (not just display name), you need your own mail server.

### Option A: VPS with Postfix (Recommended)

**Cost:** $5-10/month for VPS

1. **Get a VPS**
   - DigitalOcean, Vultr, Linode, or Hetzner
   - Choose Ubuntu 22.04
   - Ensure port 25 is not blocked (some providers block it)

2. **Install Postfix**
   ```bash
   apt update && apt install postfix mailutils -y
   # Select "Internet Site" during setup
   # Enter your domain name
   ```

3. **Configure Postfix for Spoofing**
   ```bash
   # Edit /etc/postfix/main.cf
   nano /etc/postfix/main.cf
   
   # Add/modify these lines:
   smtpd_sender_restrictions = 
   smtpd_recipient_restrictions = permit_mynetworks, permit_sasl_authenticated, reject_unauth_destination
   ```

4. **Set up SASL Authentication**
   ```bash
   apt install libsasl2-modules sasl2-bin -y
   
   # Create password file
   echo "username:password" > /etc/postfix/sasl_passwd
   postmap /etc/postfix/sasl_passwd
   chmod 600 /etc/postfix/sasl_passwd
   
   # Restart
   systemctl restart postfix
   ```

5. **Use in SocialFish**
   ```
   SMTP Server: your-vps-ip
   Port: 25 or 587
   Username: username
   Password: password
   From Email: alerts@chase.com (fully spoofed!)
   ```

### Option B: Docker Mail Server

```bash
# Quick setup with docker-mailserver
docker run -d \
  --name mailserver \
  -p 25:25 -p 587:587 \
  -e PERMIT_DOCKER=network \
  -e ENABLE_SPAMASSASSIN=0 \
  -e ENABLE_CLAMAV=0 \
  mailserver/docker-mailserver
```

---

## Improving Deliverability

### 1. Set Up SPF Record
Add to your domain's DNS:
```
Type: TXT
Name: @
Value: v=spf1 ip4:YOUR_SERVER_IP ~all
```

### 2. Set Up DKIM
```bash
# Generate DKIM key
opendkim-genkey -s mail -d yourdomain.com

# Add to DNS:
Type: TXT
Name: mail._domainkey
Value: [contents of mail.txt file]
```

### 3. Set Up DMARC
```
Type: TXT
Name: _dmarc
Value: v=DMARC1; p=none; rua=mailto:dmarc@yourdomain.com
```

---

## Troubleshooting

### "Authentication Failed"
- Double-check username/password
- For Gmail: ensure you're using App Password, not regular password
- For API-based providers: username might be literal "apikey"

### "Connection Refused"
- Check port (587 for TLS, 465 for SSL, 25 for unencrypted)
- Firewall may be blocking outbound SMTP
- Try alternate ports: 2525, 587, 465

### "Emails Going to Spam"
- Warm up new accounts slowly (start with 10-20/day)
- Avoid spam trigger words in subject
- Ensure proper SPF/DKIM if using custom domain
- Use Direct MX method for targets with weak mail servers

### "Sender Address Rejected"
- Most providers don't allow From address spoofing
- Use display name spoofing instead
- For full spoofing, use self-hosted server

---

## Quick Reference

| Provider | SMTP Host | Port | Notes |
|----------|-----------|------|-------|
| Gmail | smtp.gmail.com | 587 | Use App Password |
| Brevo | smtp-relay.brevo.com | 587 | Use SMTP key |
| SMTP2GO | mail.smtp2go.com | 587 | Create SMTP user |
| SendGrid | smtp.sendgrid.net | 587 | Username: "apikey" |
| Mailjet | in-v3.mailjet.com | 587 | Use API credentials |

---

## Security Notice

This tool is intended for **authorized penetration testing** and **security awareness training** only. Unauthorized use of email spoofing techniques may violate:

- Computer Fraud and Abuse Act (US)
- CAN-SPAM Act (US)
- GDPR (EU)
- Local cybercrime laws

Always obtain written authorization before conducting phishing simulations.


 copilot
 --resume=14a13888-1454-404a-9f70-7ea929df0e91
