import dns.resolver


def get_mx_records(domain: str) -> list[str]:
    """
    Resolve MX records sorted by priority (lowest first).
    Fall back to A then AAAA when no MX exists.
    Returns empty list when domain is missing or has no mail records.
    """
    domain = domain.lower().strip().rstrip(".")
    try:
        answers = dns.resolver.resolve(domain, "MX")
        sorted_mx = sorted(answers, key=lambda record: record.preference)
        return [str(record.exchange).rstrip(".") for record in sorted_mx]
    except dns.resolver.NXDOMAIN:
        return []
    except dns.resolver.NoAnswer:
        return _fallback_mail_hosts(domain)
    except (dns.resolver.NoNameservers, dns.exception.Timeout):
        return []


def _fallback_mail_hosts(domain: str) -> list[str]:
    for record_type in ("A", "AAAA"):
        try:
            dns.resolver.resolve(domain, record_type)
            return [domain]
        except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN, dns.resolver.NoNameservers):
            continue
        except dns.exception.Timeout:
            return []
    return []
