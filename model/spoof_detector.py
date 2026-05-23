import re

TRUSTED_DOMAIN = "kpa.com"

def is_fake_kpa(email):

    match = re.search(
        r'@(.+)$',
        email.lower()
    )

    if not match:
        return True

    domain = match.group(1)

    # Official KPA emails
    if domain == TRUSTED_DOMAIN:
        return False

    # Everything else is treated as external/suspicious
    return True