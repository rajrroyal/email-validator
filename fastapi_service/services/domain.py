from datetime import datetime

import whois


def domain_age(domain: str) -> int:
    try:
        data = whois.whois(domain)
        created = data.creation_date
        if isinstance(created, list):
            created = created[0]
        if not created:
            return 0
        delta = datetime.utcnow() - created.replace(tzinfo=None)
        return max(delta.days, 0)
    except Exception:
        return 0


