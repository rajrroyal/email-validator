from email_validator import EmailNotValidError, validate_email


def normalize_and_validate(address: str) -> tuple[str | None, str | None, str | None, bool]:
    """Validate RFC syntax and return normalized email, local part, domain."""
    cleaned = address.strip()
    if not cleaned:
        return None, None, None, False
    try:
        validated = validate_email(cleaned, check_deliverability=False)
        domain = validated.domain.lower()
        normalized = f"{validated.local_part}@{domain}"
        return normalized, validated.local_part, domain, True
    except EmailNotValidError:
        return None, None, None, False


def is_syntax_valid(address: str) -> bool:
    _, _, _, valid = normalize_and_validate(address)
    return valid
