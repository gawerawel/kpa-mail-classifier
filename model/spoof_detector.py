import re
from difflib import SequenceMatcher

TRUSTED_DOMAIN = "kpa.com"

def is_fake_kpa(email):
    match = re.search(r'@(.+)$', email.lower())

    if not match:
        return False

    domain = match.group(1)

    if domain == TRUSTED_DOMAIN:
        return False

    similarity = SequenceMatcher(None, domain, TRUSTED_DOMAIN).ratio()

    suspicious_domains = [
        "kpaa.com",
        "kpay.com",
        "kpa.co",
        "kpa-security.com",
        "k-pa.com"
    ]

    return similarity > 0.65 or domain in suspicious_domains