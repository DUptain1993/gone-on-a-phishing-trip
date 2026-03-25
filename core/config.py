import os
import secrets
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# COMPRESS APP --------------------------------------------------------------------------------------------------
COMPRESS_MIMETYPES = ['text/html', 'text/css', 'text/xml', 'application/json', 'application/javascript']
COMPRESS_LEVEL = 6
COMPRESS_MIN_SIZE = 500
# ---------------------------------------------------------------------------------------------------------------

# LOCAL CONFIGS--------------------------------------------------------------------------------------------------
DATABASE = os.getenv('DATABASE_PATH', './database.db')

# Default URLs
url = os.getenv('DEFAULT_CLONE_URL', 'https://github.com/UndeadSec/SocialFish')
red = os.getenv('DEFAULT_REDIRECT_URL', 'https://github.com/UndeadSec/SocialFish')
sta = 'x'

# Security - Generate secure secret key if not provided
APP_SECRET_KEY = os.getenv('SECRET_KEY')
if not APP_SECRET_KEY or APP_SECRET_KEY == 'your-secret-key-here-change-this-to-something-random':
    APP_SECRET_KEY = secrets.token_hex(32)
    print('[!] Warning: Using auto-generated SECRET_KEY. Set SECRET_KEY in .env for persistence.')

# Admin credentials from environment
ADMIN_USERNAME = os.getenv('ADMIN_USERNAME', 'admin')
ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD', 'changeme')

# Server configuration
HOST = os.getenv('HOST', '0.0.0.0')
PORT = int(os.getenv('PORT', 5000))
FLASK_ENV = os.getenv('FLASK_ENV', 'production')
FLASK_DEBUG = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'

# Rate limiting
RATELIMIT_ENABLED = os.getenv('RATELIMIT_ENABLED', 'True').lower() == 'true'
RATELIMIT_DEFAULT = os.getenv('RATELIMIT_DEFAULT', '200 per day;50 per hour')
RATELIMIT_STORAGE_URL = 'memory://'

# Logging
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FILE = os.getenv('LOG_FILE', 'socialfish.log')

# Session security
SESSION_COOKIE_SECURE = FLASK_ENV == 'production'  # Only send cookie over HTTPS in production
SESSION_COOKIE_HTTPONLY = True  # Prevent JavaScript access to session cookie
SESSION_COOKIE_SAMESITE = 'Lax'  # CSRF protection
PERMANENT_SESSION_LIFETIME = 3600  # 1 hour

# CSRF Protection
WTF_CSRF_ENABLED = True
WTF_CSRF_TIME_LIMIT = None  # No time limit for CSRF tokens
# ---------------------------------------------------------------------------------------------------------------