#!/usr/bin/env python3
"""Simple URL masker that creates ONE working link"""

def mask_url(original_url, domain="xxxaccountsxxx.online"):
    """
    Create a single masked URL using the real domain
    Returns: https://xxxaccountsxxx.online/secure/verify
    """
    # Use your real domain with a secure-looking path
    masked_url = f"https://{domain}/secure/verify"
    
    return masked_url

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        url = sys.argv[1]
        print(mask_url(url))
    else:
        print(mask_url("http://localhost:5000/"))
