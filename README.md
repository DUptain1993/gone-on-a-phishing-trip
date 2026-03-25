<p align="center">
  <img src="https://raw.githubusercontent.com/UndeadSec/SocialFishMobile/master/content/logo.png" width="200"/>
</a></p>
<h1 align="center">SocialFish v3.1</h1>

<p align="center">
  <strong>Advanced Phishing Simulation & Training Framework</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue.svg" alt="Python 3.12">
  <img src="https://img.shields.io/badge/Flask-3.1-green.svg" alt="Flask 3.1">
  <img src="https://img.shields.io/badge/Docker-Ready-blue.svg" alt="Docker">
  <img src="https://img.shields.io/badge/License-GPL--3.0-red.svg" alt="License">
</p>

---

## 🚀 What's New in v3.1

SocialFish has been completely modernized and enhanced with:

### 🔒 **Security Improvements**
- ✅ **Fixed SQL Injection vulnerabilities** - All queries now use parameterized statements
- ✅ **Bcrypt password hashing** - Secure credential storage
- ✅ **CSRF Protection** - Flask-WTF implementation
- ✅ **Rate Limiting** - Prevent brute force attacks
- ✅ **Secure session management** - HTTPOnly, SameSite cookies
- ✅ **Environment-based configuration** - No hardcoded secrets

### ⚙️ **Technical Updates**
- ✅ **Python 3.12** - Latest stable Python
- ✅ **Updated dependencies** - All packages to latest versions
- ✅ **Production-ready** - Gunicorn WSGI server included
- ✅ **Structured logging** - Rotating file logs with levels
- ✅ **Docker optimization** - Multi-stage builds, non-root user
- ✅ **Error handling** - Comprehensive exception management

### 🎯 **New Features**
- ✅ **CSV/JSON Export** - Export captured credentials
- ✅ **Database Backup** - One-click backup functionality
- ✅ **Enhanced API** - Better error handling and responses
- ✅ **Input validation** - Sanitization and validation throughout
- ✅ **Flash messages** - User feedback on all actions

### 📚 **Documentation**
- ✅ **Comprehensive USAGE.md** - Complete setup and operation guide
- ✅ **API Documentation** - Full endpoint reference
- ✅ **Security best practices** - Deployment guidelines
- ✅ **Troubleshooting guide** - Common issues and solutions

---

## 📖 Quick Start

### Option 1: Docker (Recommended)

```bash
# Clone repository
git clone https://github.com/UndeadSec/SocialFish.git
cd SocialFish

# Configure environment
cp .env.example .env
nano .env  # Set ADMIN_USERNAME, ADMIN_PASSWORD, SECRET_KEY

# Start with Docker
docker compose up -d

# Access admin panel
# Navigate to: http://localhost:5000/neptune
```

### Option 2: Local Installation

```bash
# Clone repository
git clone https://github.com/UndeadSec/SocialFish.git
cd SocialFish

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
nano .env  # Set ADMIN_USERNAME, ADMIN_PASSWORD, SECRET_KEY

# Run application
python3 SocialFish.py
# OR for production:
gunicorn -c gunicorn.conf.py SocialFish:app

# Access admin panel
# Navigate to: http://localhost:5000/neptune
```

---

## 📚 Documentation

**📘 [Complete Usage Guide →](USAGE.md)**

The comprehensive USAGE.md covers:
- ✅ Installation & Setup
- ✅ Configuration Options
- ✅ Admin Panel Usage
- ✅ Phishing Campaign Creation
- ✅ API Integration
- ✅ Production Deployment
- ✅ Security Best Practices
- ✅ Troubleshooting

---

## 🎯 Features

### Phishing Campaign Management
- 🌐 **Website Cloning** - Clone any website for phishing simulation
- 📝 **Custom Templates** - Create custom phishing pages
- 🎣 **Credential Capture** - Automatic credential harvesting
- 📊 **Real-time Dashboard** - Monitor campaigns in real-time

### Analysis & Reporting
- 🗺️ **IP Geolocation** - Track visitor locations
- 🔍 **Port Scanning** - Nmap integration for target analysis
- 📈 **Statistics** - Detailed campaign metrics
- 📄 **PDF Reports** - Professional report generation

### Integration & Automation
- 🔌 **RESTful API** - Full API for automation
- 📱 **Mobile App Support** - Compatible with SocialFish Mobile
- 🐝 **BeEF Integration** - Browser Exploitation Framework support
- 📧 **Email Campaigns** - SMTP integration for phishing emails

### Security & Management
- 🔐 **Multi-user Support** - Professional and company management
- 💾 **Data Export** - CSV/JSON export capabilities
- 🛡️ **Rate Limiting** - Built-in protection against abuse
- 📝 **Comprehensive Logging** - Detailed audit trails

---

## ⚙️ Configuration

### Essential Settings

Edit `.env` file:

```ini
# Admin Credentials - CHANGE THESE!
ADMIN_USERNAME=admin
ADMIN_PASSWORD=your_strong_password_here

# Security - Generate with: python3 -c "import secrets; print(secrets.token_hex(32))"
SECRET_KEY=your_random_secret_key_here

# Server
HOST=0.0.0.0
PORT=5000
FLASK_ENV=production
FLASK_DEBUG=False

# Features
RATELIMIT_ENABLED=True
LOG_LEVEL=INFO
```

See [USAGE.md](USAGE.md) for complete configuration guide.

---

## 🔒 Security

### Important Security Notes

⚠️ **Before Deployment:**
1. Change default `ADMIN_USERNAME` and `ADMIN_PASSWORD`
2. Generate a secure `SECRET_KEY`
3. Enable HTTPS in production
4. Keep `RATELIMIT_ENABLED=True`
5. Review firewall rules
6. Monitor logs regularly

### Responsible Use

SocialFish is designed for:
- ✅ **Authorized security testing**
- ✅ **Security awareness training**
- ✅ **Red team exercises**
- ✅ **Educational demonstrations**

**Always obtain explicit written permission before testing.**

---

## 📦 Requirements

- **Python:** 3.8+ (3.12+ recommended)
- **OS:** Linux, macOS, Windows
- **RAM:** 512MB minimum, 2GB recommended
- **Disk:** 1GB minimum

### Python Dependencies

All dependencies are in `requirements.txt`:
- Flask 3.1.3 (Web framework)
- Flask-Login 0.6.3 (Authentication)
- Flask-WTF 1.2.2 (CSRF protection)
- Flask-Limiter 3.8.0 (Rate limiting)
- bcrypt 4.2.1 (Password hashing)
- python-dotenv 1.0.1 (Environment config)
- gunicorn 23.0.0 (Production server)
- And more...

---

## 🐳 Docker

The Docker setup includes:
- Multi-stage builds for smaller images
- Non-root user for security
- Health checks
- Volume persistence
- Logging configuration

```bash
# Start services
docker compose up -d

# View logs
docker compose logs -f

# Stop services
docker compose down
```

---

## 🔌 API Usage

Example API calls:

```bash
# Get statistics
curl http://localhost:5000/api/statistics/YOUR_API_KEY

# Get captured credentials
curl http://localhost:5000/api/getJson/YOUR_API_KEY

# Configure campaign
curl -X POST http://localhost:5000/api/configure \
  -H "Content-Type: application/json" \
  -d '{
    "key": "YOUR_API_KEY",
    "sta": "clone",
    "url": "https://example.com",
    "red": "https://example.com"
  }'
```

See [USAGE.md](USAGE.md) for complete API documentation.

---

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

Areas for contribution:
- 🐛 Bug fixes
- 🆕 New features
- 📚 Documentation improvements
- 🌐 Translations
- 🧪 Testing

---

## 📱 Related Projects

- **[SocialFish Mobile](https://github.com/UndeadSec/SocialFishMobile)** - Mobile controller for SocialFish
- **[SocialFish SharkNet](https://github.com/UndeadSec/SocialFish/releases/tag/sharkNet)** - Legacy version with Ngrok integration

---

## 👥 Maintainers

- **Alisson Moretto** - [@UndeadSec](https://github.com/UndeadSec) - [Twitter](https://twitter.com/UndeadSec)
- **Vandré Augusto** - [@dr1nK0Rdi3](https://github.com/dr1nk0rdi3) - [Twitter](https://twitter.com/Dr1nkOrdi3)

### Documentation
- **Fernando Bellincanta** - [@ErvalhouS](https://github.com/ErvalhouS) - [Twitter](https://twitter.com/ErvalhouS)

---

## 📄 License

This project is licensed under the GNU General Public License v3.0 - see the [LICENSE](LICENSE) file for details.

---

## ⚖️ Legal Disclaimer

### TO BE USED FOR EDUCATIONAL PURPOSES ONLY

The use of SocialFish is **COMPLETE RESPONSIBILITY of the END-USER**. Developers assume **NO LIABILITY** and are **NOT RESPONSIBLE** for any misuse or damage caused by this program.

**From the LICENSE:**
> "DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
> FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
> DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
> SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
> CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
> OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
> OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE."

### Authorized Use Only

This tool must **ONLY** be used for:
- Authorized penetration testing
- Security research with permission
- Educational purposes in controlled environments
- Security awareness training programs

**Unauthorized use is illegal and unethical.**

---

## 🌟 Star History

If you find SocialFish useful, please ⭐ star this repository!

---

## 📞 Community & Support

- **Website:** [undeadsec.com](https://www.undeadsec.com)
- **Twitter:** [@UndeadSec](https://twitter.com/UndeadSec)
- **Telegram:** [t.me/UndeadSec](https://t.me/UndeadSec)
- **YouTube:** [youtube.com/c/UndeadSec](https://youtube.com/c/UndeadSec)
- **Issues:** [GitHub Issues](https://github.com/UndeadSec/SocialFish/issues)

---

<p align="center">
  <strong>Built with ❤️ by the UndeadSec Team</strong><br>
  BRAZIL 🇧🇷
</p>

<p align="center">
  <sub>v3.1 - March 2026</sub>
</p>
