def score_result(
    syntax_valid: bool,
    mx_records: list[str],
    smtp_connect: bool,
    inbox_exists: bool,
    catch_all: bool,
    disposable: bool,
    domain_age_days: int = 0,
) -> tuple[int, str]:
    """
    Calculate email deliverability score and status.
    
    Spam indicators (disposable, new domains, catch-all) will prevent
    emails from being marked as "valid" regardless of other checks.
    """
    # If disposable email, automatically mark as invalid (spam indicator)
    if disposable:
        return 0, "invalid"
    
    score = 0
    
    # Syntax validation (required but not sufficient)
    if syntax_valid:
        score += 20
    else:
        return 0, "invalid"  # Invalid syntax = invalid email
    
    # MX records (required for email delivery)
    if mx_records:
        score += 20
    else:
        # No MX records means email cannot be delivered
        return max(score, 20), "invalid"
    
    # SMTP connectivity (indicates mail server is reachable)
    if smtp_connect:
        score += 25
    else:
        # Can't connect to mail server = likely invalid
        return max(score, 40), "invalid"
    
    # Inbox existence (most reliable check)
    if inbox_exists:
        score += 25
    else:
        # Inbox doesn't exist = email is invalid
        return max(score, 45), "invalid"
    
    # Domain age factor (new domains < 30 days are suspicious)
    if domain_age_days > 0:
        if domain_age_days < 30:
            score -= 15  # Significant penalty for very new domains
        elif domain_age_days < 90:
            score -= 5   # Small penalty for relatively new domains
        # Domains > 90 days get no penalty (considered established)
    
    # Catch-all domains are less reliable (accept all emails)
    if catch_all:
        score -= 10  # Increased penalty for catch-all (was 5)
    
    # Ensure score stays within bounds
    score = max(0, min(100, score))
    
    # Determine status with stricter rules for spam prevention
    # Disposable emails already handled above (always invalid)
    if catch_all and domain_age_days < 30:
        # Catch-all + new domain = highly suspicious
        status = "invalid"
    elif domain_age_days == 0:
        # Unknown domain age - treat as suspicious, cannot be "valid"
        if score >= 60:
            status = "risky"
        else:
            status = "invalid"
    elif score >= 80 and domain_age_days >= 30:
        status = "valid"
    elif score >= 70 and domain_age_days >= 90:
        status = "valid"
    elif score >= 60:
        status = "risky"
    else:
        status = "invalid"
    
    return score, status


