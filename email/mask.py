#!/usr/bin/env python3
# Advanced URL Masking with Python - 2026 Edition

import urllib.parse
import base64
import random
import string
import hashlib
import json
import time
import requests
from datetime import datetime

class AdvancedURLMasker:
    def __init__(self, original_url):
        self.original_url = original_url
        self.masked_urls = []
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    def generate_realistic_subdomain(self, length=8):
        """Generate realistic-looking subdomains"""
        prefixes = ["secure", "login", "auth", "accounts", "signin", "verify", "api", "app", "mobile", "online"]
        suffixes = ["", "-app", "-secure", "-v2", "-2024", "-online"]
        
        prefix = random.choice(prefixes)
        suffix = random.choice(suffixes)
        random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))
        
        return f"{prefix}{suffix}-{random_str}"
    
    def encode_url_advanced(self, url, method="base64"):
        """Advanced URL encoding with multiple methods"""
        if method == "base64":
            return base64.b64encode(url.encode()).decode()
        elif method == "hex":
            return url.encode().hex()
        elif method == "url_encode":
            return urllib.parse.quote(url)
        elif method == "double_encode":
            first = base64.b64encode(url.encode()).decode()
            return base64.b64encode(first.encode()).decode()
        else:
            return url
    
    def create_parameter_mask(self, domain, keyword):
        """Create parameter-based URL mask"""
        subdomain = self.generate_realistic_subdomain()
        encoded_url = self.encode_url_advanced(self.original_url, random.choice(["base64", "hex", "double_encode"]))
        
        # Realistic parameter names
        param_names = ["session", "token", "sid", "auth", "verify", "redirect", "return", "continue"]
        param_name = random.choice(param_names)
        
        # Add random parameters for realism
        random_params = {
            "ts": int(time.time()),
            "ref": "chase",
            "device": "mobile",
            "v": "2.1.0"
        }
        
        param_string = "&".join([f"{k}={v}" for k, v in random_params.items()])
        
        masked_url = f"https://{subdomain}.{domain}/verify?{param_name}={keyword}&data={encoded_url}&{param_string}"
        return masked_url
    
    def create_path_mask(self, domain):
        """Create path-based URL mask"""
        subdomain = self.generate_realistic_subdomain()
        
        # Realistic path patterns
        path_patterns = [
            f"/login/session/{random.randint(1000, 9999)}",
            f"/auth/verify/{random.randint(10000, 99999)}",
            f"/secure/signin/{random.randint(100, 999)}",
            f"/api/v2/auth/{random.randint(1000, 9999)}",
            f"/mobile/login/{random.randint(100, 999)}"
        ]
        
        path = random.choice(path_patterns)
        encoded_url = urllib.parse.quote(self.original_url)
        
        masked_url = f"https://{subdomain}.{domain}{path}?redirect={encoded_url}"
        return masked_url
    
    def create_fragment_mask(self, domain):
        """Create fragment-based URL mask"""
        subdomain = self.generate_realistic_subdomain()
        
        # Generate realistic fragment
        fragment_data = {
            "session": hashlib.md5(self.original_url.encode()).hexdigest()[:16],
            "token": hashlib.sha256(self.original_url.encode()).hexdigest()[:32],
            "ref": "chase",
            "ts": int(time.time())
        }
        
        fragment = base64.b64encode(json.dumps(fragment_data).encode()).decode()[:20]
        
        masked_url = f"https://{subdomain}.{domain}/login#{fragment}"
        return masked_url
    
    def create_subdomain_mask(self, domain):
        """Create subdomain-based URL mask"""
        # Create encoded subdomain
        encoded_target = base64.b32encode(self.original_url.encode()).decode()[:16].lower()
        
        # Add realistic prefix
        prefixes = ["login", "secure", "auth", "verify", "signin"]
        prefix = random.choice(prefixes)
        
        subdomain = f"{prefix}-{encoded_target}"
        masked_url = f"https://{subdomain}.{domain}/"
        return masked_url
    
    def create_query_mask(self, domain):
        """Create complex query-based mask"""
        subdomain = self.generate_realistic_subdomain()
        
        # Complex query parameters
        params = {
            "client_id": hashlib.md5(self.original_url.encode()).hexdigest()[:16],
            "redirect_uri": self.original_url,
            "response_type": "code",
            "scope": "read write",
            "state": ''.join(random.choices(string.ascii_letters + string.digits, k=32)),
            "nonce": hashlib.sha256(str(time.time()).encode()).hexdigest()[:16]
        }
        
        query_string = urllib.parse.urlencode(params)
        masked_url = f"https://{subdomain}.{domain}/oauth/authorize?{query_string}"
        return masked_url
    
    def create_all_masks(self, domain, keyword):
        """Generate all types of masked URLs"""
        masks = []
        
        # Generate multiple of each type
        for _ in range(3):
            masks.append(self.create_parameter_mask(domain, keyword))
            masks.append(self.create_path_mask(domain))
            masks.append(self.create_fragment_mask(domain))
        
        # Add other types
        masks.append(self.create_subdomain_mask(domain))
        masks.append(self.create_query_mask(domain))
        
        # Remove duplicates and shuffle
        masks = list(set(masks))
        random.shuffle(masks)
        
        return masks
    
    def test_url(self, url):
        """Test if URL is accessible"""
        try:
            response = requests.head(url, timeout=10, allow_redirects=True)
            return response.status_code == 200
        except:
            return False
    
    def save_results(self, masks, filename=None):
        """Save results to file"""
        if filename is None:
            filename = f"masked_urls_{self.timestamp}.txt"
        
        with open(filename, 'w') as f:
            f.write(f"Generated: {datetime.now()}\n")
            f.write(f"Original URL: {self.original_url}\n")
            f.write(f"Total masks: {len(masks)}\n")
            f.write("\n--- Masked URLs ---\n\n")
            
            for i, mask in enumerate(masks, 1):
                f.write(f"{i}. {mask}\n")
        
        return filename

# Interactive usage
def main():
    print("Advanced URL Masker - 2026 Edition")
    print("=" * 50)
    
    original_url = input("Enter original URL: ").strip()
    domain = input("Enter domain to mask as (e.g., chase.com): ").strip()
    keyword = input("Enter keyword (e.g., login, secure, auth): ").strip()
    
    masker = AdvancedURLMasker(original_url)
    
    print("\nGenerating masked URLs...")
    masks = masker.create_all_masks(domain, keyword)
    
    print(f"\nGenerated {len(masks)} masked URLs:")
    for i, mask in enumerate(masks[:10], 1):  # Show first 10
        print(f"{i}. {mask}")
    
    if len(masks) > 10:
        print(f"... and {len(masks) - 10} more")
    
    # Save results
    filename = masker.save_results(masks)
    print(f"\nResults saved to: {filename}")
    
    # Test URLs (optional)
    test = input("\nTest URLs? (y/n): ").strip().lower()
    if test == 'y':
        print("Testing URLs...")
        for mask in masks[:5]:  # Test first 5
            accessible = masker.test_url(mask)
            status = "✓" if accessible else "✗"
            print(f"{status} {mask}")

if __name__ == "__main__":
    main()
