FREE_PROVIDER_DOMAINS: frozenset[str] = frozenset(
    {
        "gmail.com",
        "googlemail.com",
        "outlook.com",
        "hotmail.com",
        "live.com",
        "msn.com",
        "yahoo.com",
        "yahoo.co.uk",
        "yahoo.co.in",
        "ymail.com",
        "icloud.com",
        "me.com",
        "mac.com",
        "aol.com",
        "protonmail.com",
        "proton.me",
        "pm.me",
        "zoho.com",
        "mail.com",
        "gmx.com",
        "gmx.net",
        "yandex.com",
        "yandex.ru",
    }
)

# MX host fragments for providers that often mask mailbox verification.
POLICY_MX_PATTERNS: tuple[str, ...] = (
    "google.com",
    "googlemail.com",
    "outlook.com",
    "protection.outlook.com",
    "yahoodns.net",
    "mail.icloud.com",
    "mimecast.com",
    "pphosted.com",
    "messagelabs.com",
    "barracudanetworks.com",
    "proofpoint.com",
)


def is_free_provider(domain: str) -> bool:
    return domain.lower().strip() in FREE_PROVIDER_DOMAINS


def mx_policy_warnings(mx_hosts: list[str]) -> list[str]:
    warnings: list[str] = []
    seen: set[str] = set()
    for host in mx_hosts:
        host_lower = host.lower()
        for pattern in POLICY_MX_PATTERNS:
            if pattern in host_lower and pattern not in seen:
                seen.add(pattern)
                warnings.append(
                    f"MX host '{host}' belongs to a provider that may mask mailbox verification"
                )
                break
    return warnings
