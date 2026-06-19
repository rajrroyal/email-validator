ROLE_LOCAL_PARTS: frozenset[str] = frozenset(
    {
        "info",
        "support",
        "admin",
        "sales",
        "noreply",
        "no-reply",
        "no_reply",
        "contact",
        "hello",
        "help",
        "billing",
        "marketing",
        "team",
        "webmaster",
        "postmaster",
        "abuse",
        "service",
        "office",
        "enquiries",
        "inquiries",
        "feedback",
        "mailer-daemon",
        "hostmaster",
        "root",
        "jobs",
        "careers",
        "press",
        "media",
        "news",
        "accounts",
        "orders",
    }
)


def is_role_account(local_part: str) -> bool:
    normalized = local_part.lower().strip()
    if normalized in ROLE_LOCAL_PARTS:
        return True
    # Prefix patterns like admin-team, support-desk
    for role in ROLE_LOCAL_PARTS:
        if normalized.startswith(f"{role}-") or normalized.startswith(f"{role}."):
            return True
    return False
