#!/usr/bin/env python3
"""
Chase Email Template - Based on Real Chase Security Alert
Uses actual Chase email structure for maximum authenticity
"""

import smtplib
import ssl
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formataddr, formatdate, make_msgid
from datetime import datetime

logger = logging.getLogger('SocialFish.email')

class AdvancedEmailSender:
    def __init__(self, timeout=30):
        self.timeout = timeout
    
    def via_custom_smtp(self, target_email, smtp_host, smtp_port, smtp_user, smtp_password,
                        from_email, display_name, subject, html_body, text_body=None):
        """Send via SMTP with display name spoofing"""
        msg = MIMEMultipart('alternative')
        
        # Use authenticated user as actual sender
        msg['From'] = formataddr((display_name, smtp_user))
        msg['To'] = target_email
        msg['Subject'] = subject
        msg['Date'] = formatdate(localtime=True)
        msg['Message-ID'] = make_msgid(domain=smtp_user.split('@')[1])
        
        if text_body:
            msg.attach(MIMEText(text_body, 'plain', 'utf-8'))
        msg.attach(MIMEText(html_body, 'html', 'utf-8'))
        
        try:
            context = ssl.create_default_context()
            logger.info(f"[SMTP] Connecting to {smtp_host}:{smtp_port}...")
            
            if smtp_port == 465:
                with smtplib.SMTP_SSL(smtp_host, smtp_port, timeout=self.timeout, context=context) as server:
                    logger.info(f"[SMTP-SSL] Connected, logging in as {smtp_user}...")
                    server.login(smtp_user, smtp_password)
                    logger.info(f"[SMTP-SSL] Sending to {target_email}...")
                    server.sendmail(smtp_user, [target_email], msg.as_string())
                    logger.info(f"[SMTP-SSL] Email sent successfully!")
                    return True
            else:
                with smtplib.SMTP(smtp_host, smtp_port, timeout=self.timeout) as server:
                    server.ehlo()
                    try:
                        server.starttls(context=context)
                        server.ehlo()
                    except:
                        pass
                    logger.info(f"[SMTP] Connected, logging in as {smtp_user}...")
                    server.login(smtp_user, smtp_password)
                    logger.info(f"[SMTP] Sending to {target_email}...")
                    server.sendmail(smtp_user, [target_email], msg.as_string())
                    logger.info(f"[SMTP] Email sent successfully!")
                    return True
        except smtplib.SMTPAuthenticationError as e:
            logger.error(f"[SMTP] Authentication failed: {e}")
            return False
        except Exception as e:
            logger.error(f"[SMTP] Failed: {e}")
            return False


def get_chase_template(phishing_url, target_name="Customer"):
    """
    Generate Chase email template based on real Chase security alerts
    Subtle, professional, realistic
    """
    current_date = datetime.now().strftime("%A, %B %d, %Y")
    current_time = datetime.now().strftime("%I:%M %p")
    
    text = f"""
Chase security alert: You signed in with a new device

Hi,

We noticed you signed in to your Chase account with a new device.

Date: {current_date} at {current_time} ET
Device: Chrome on Windows
Location: United States

If this was you, you can ignore this message.

If you didn't sign in, please review your recent activity:
{phishing_url}

Thank you,
Chase

JPMorgan Chase Bank, N.A. Member FDIC
Equal Housing Lender
"""
    
    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Chase security alert</title>
</head>
<body style="margin:0;padding:0;background-color:#d7dbe0;font-family:Arial,Helvetica,sans-serif;">
<table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#d7dbe0;padding:20px 0;">
<tr>
<td align="center">
<table width="600" cellpadding="0" cellspacing="0" border="0" style="background-color:#ffffff;max-width:600px;">
<tr>
<td style="background-color:#002d72;padding:20px;text-align:left;">
<span style="color:#ffffff;font-size:28px;font-weight:bold;letter-spacing:-1px;">Chase</span>
</td>
</tr>
<tr>
<td style="padding:30px 40px;">
<h1 style="color:#002d72;font-size:24px;font-weight:normal;margin:0 0 20px;">You signed in with a new device</h1>
<p style="color:#333333;font-size:15px;line-height:1.6;margin:0 0 20px;">Hi,</p>
<p style="color:#333333;font-size:15px;line-height:1.6;margin:0 0 20px;">We noticed you signed in to your Chase account with a new device.</p>
<table width="100%" cellpadding="15" cellspacing="0" border="0" style="background-color:#f5f5f5;margin:20px 0;">
<tr>
<td>
<p style="color:#333333;font-size:14px;line-height:1.6;margin:0;"><strong>Date:</strong> {current_date} at {current_time} ET</p>
<p style="color:#333333;font-size:14px;line-height:1.6;margin:10px 0 0;"><strong>Device:</strong> Chrome on Windows</p>
<p style="color:#333333;font-size:14px;line-height:1.6;margin:10px 0 0;"><strong>Location:</strong> United States</p>
</td>
</tr>
</table>
<p style="color:#333333;font-size:15px;line-height:1.6;margin:0 0 10px;">If this was you, you can ignore this message.</p>
<p style="color:#333333;font-size:15px;line-height:1.6;margin:0 0 25px;">If you didn't sign in, please review your recent activity.</p>
<table cellpadding="0" cellspacing="0" border="0">
<tr>
<td style="background-color:#117aca;border-radius:4px;padding:14px 30px;">
<a href="{phishing_url}" style="color:#ffffff;font-size:15px;text-decoration:none;display:block;">Review activity</a>
</td>
</tr>
</table>
<p style="color:#666666;font-size:13px;line-height:1.6;margin:30px 0 0;">Thank you,<br>Chase</p>
</td>
</tr>
<tr>
<td style="background-color:#f5f5f5;padding:20px 40px;border-top:1px solid #dddddd;">
<p style="color:#666666;font-size:11px;line-height:1.5;margin:0;">
JPMorgan Chase Bank, N.A. Member FDIC<br>
Equal Housing Lender
</p>
<p style="color:#666666;font-size:11px;line-height:1.5;margin:10px 0 0;">
&copy; 2026 JPMorgan Chase & Co.
</p>
</td>
</tr>
</table>
</td>
</tr>
</table>
</body>
</html>"""
    
    return text, html


def get_microsoft_template(phishing_url, target_email):
    """Microsoft template"""
    current_date = datetime.now().strftime("%B %d, %Y")
    current_time = datetime.now().strftime("%I:%M %p")
    
    text = f"""
Microsoft account

New sign-in

We noticed a new sign-in to your Microsoft account {target_email}

Date: {current_date} at {current_time}
Browser: Chrome
Operating system: Windows 11

If this was you, you can safely ignore this email.

If this wasn't you, review your recent activity:
{phishing_url}

Thanks,
The Microsoft account team
"""
    
    html = f"""<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"></head>
<body style="margin:0;padding:0;font-family:'Segoe UI',Arial,sans-serif;background:#f3f2f1;">
<table width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;margin:20px auto;background:#fff;">
<tr><td style="padding:25px 30px;border-bottom:1px solid #eee;">
<span style="color:#0078d4;font-size:22px;font-weight:600;">Microsoft account</span>
</td></tr>
<tr><td style="padding:35px 30px;">
<h2 style="color:#333;font-size:22px;margin:0 0 20px;font-weight:500;">New sign-in</h2>
<p style="color:#444;font-size:14px;line-height:1.7;margin:0 0 20px;">We noticed a new sign-in to your Microsoft account <strong>{target_email}</strong></p>
<table style="background:#f8f9fa;padding:20px;margin:0 0 25px;width:100%;border-radius:4px;">
<tr><td style="color:#444;font-size:14px;line-height:1.8;">
<strong>Date:</strong> {current_date} at {current_time}<br>
<strong>Browser:</strong> Chrome<br>
<strong>Operating system:</strong> Windows 11
</td></tr>
</table>
<p style="color:#444;font-size:14px;line-height:1.7;margin:0 0 10px;">If this was you, you can safely ignore this email.</p>
<p style="color:#444;font-size:14px;line-height:1.7;margin:0 0 25px;">If this wasn't you, review your recent activity:</p>
<table cellpadding="0" cellspacing="0">
<tr><td style="background:#0078d4;border-radius:4px;padding:12px 30px;">
<a href="{phishing_url}" style="color:#fff;text-decoration:none;font-size:14px;">Review activity</a>
</td></tr>
</table>
<p style="color:#666;font-size:13px;line-height:1.7;margin:25px 0 0;">Thanks,<br>The Microsoft account team</p>
</td></tr>
<tr><td style="padding:25px 30px;background:#faf9f8;border-top:1px solid #eee;">
<p style="color:#888;font-size:11px;line-height:1.6;margin:0;">
Microsoft Corporation
</p>
</td></tr>
</table>
</body>
</html>"""
    
    return text, html


def get_paypal_template(phishing_url, target_name="Customer"):
    """PayPal template"""
    current_date = datetime.now().strftime("%B %d, %Y")
    current_time = datetime.now().strftime("%I:%M %p")
    
    text = f"""
PayPal

New login

Hi {target_name},

We noticed a login to your PayPal account from a new device.

Date: {current_date} at {current_time}
Device: Chrome on Windows
Location: United States

If this was you, you don't need to do anything.

If you don't recognize this login, review your account activity:
{phishing_url}

Thanks,
PayPal
"""
    
    html = f"""<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"></head>
<body style="margin:0;padding:0;font-family:Helvetica,Arial,sans-serif;background:#f5f7fa;">
<table width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;margin:20px auto;background:#fff;border-radius:8px;">
<tr><td style="padding:30px;text-align:center;border-bottom:1px solid #eee;">
<span style="color:#003087;font-size:28px;font-weight:bold;">PayPal</span>
</td></tr>
<tr><td style="padding:35px 30px;">
<h2 style="color:#333;font-size:20px;margin:0 0 20px;font-weight:500;">New login</h2>
<p style="color:#333;font-size:15px;margin:0 0 15px;">Hi {target_name},</p>
<p style="color:#444;font-size:14px;line-height:1.7;margin:0 0 20px;">We noticed a login to your PayPal account from a new device.</p>
<table style="background:#f8f9fa;padding:20px;margin:0 0 25px;width:100%;border-radius:6px;">
<tr><td style="color:#555;font-size:14px;line-height:1.8;">
<strong>Date:</strong> {current_date} at {current_time}<br>
<strong>Device:</strong> Chrome on Windows<br>
<strong>Location:</strong> United States
</td></tr>
</table>
<p style="color:#444;font-size:14px;line-height:1.7;margin:0 0 10px;">If this was you, you don't need to do anything.</p>
<p style="color:#444;font-size:14px;line-height:1.7;margin:0 0 25px;">If you don't recognize this login, review your account activity:</p>
<table cellpadding="0" cellspacing="0">
<tr><td style="background:#0070ba;border-radius:25px;padding:14px 35px;">
<a href="{phishing_url}" style="color:#fff;text-decoration:none;font-size:15px;">Review activity</a>
</td></tr>
</table>
<p style="color:#666;font-size:13px;margin:25px 0 0;">Thanks,<br>PayPal</p>
</td></tr>
<tr><td style="padding:25px 30px;background:#f8f9fa;border-top:1px solid #eee;text-align:center;">
<p style="color:#888;font-size:11px;line-height:1.6;margin:0;">
PayPal, Inc.
</p>
</td></tr>
</table>
</body>
</html>"""
    
    return text, html
