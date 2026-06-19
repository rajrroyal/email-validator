def score_result(
    syntax_valid: bool,
    mx_records: list[str],
    smtp_connect: bool,
    inbox_exists: bool,
    catch_all: bool,
    disposable: bool,
    domain_age_days: int = 0,
    is_role_account: bool = False,
    has_policy_warning: bool = False,
    verification_inconclusive: bool = False,
) -> tuple[int, str]:
    """Calculate deliverability score and final status."""
    if disposable:
        return 0, "disposable"

    if not syntax_valid:
        return 0, "invalid"

    if not mx_records:
        return 0, "invalid"

    score = 40  # syntax (20) + mx (20)

    if verification_inconclusive:
        # Policy blocks and probe limits are common; without an explicit mailbox
        # rejection we treat the address as likely deliverable.
        score = 82
        if is_role_account:
            score -= 14
        if has_policy_warning:
            score -= 4
        if catch_all:
            score -= 12
        score = max(52, min(92, score))
        if is_role_account or catch_all:
            return score, "risky"
        if score >= 75:
            return score, "valid"
        return score, "risky"

    if not smtp_connect:
        if mx_records:
            score = 58
            return score, "risky"
        return max(score, 40), "invalid"

    score += 25

    if not inbox_exists:
        return max(score, 45), "invalid"

    score += 25

    if domain_age_days > 0:
        if domain_age_days < 30:
            score -= 15
        elif domain_age_days < 90:
            score -= 5

    if catch_all:
        score -= 10

    if is_role_account:
        score -= 10

    if has_policy_warning:
        score -= 5

    score = max(0, min(100, score))

    if catch_all and domain_age_days < 30:
        status = "invalid"
    elif is_role_account:
        status = "risky"
    elif has_policy_warning and score >= 70:
        status = "risky"
    elif domain_age_days == 0:
        status = "risky" if score >= 60 else "invalid"
    elif score >= 80 and domain_age_days >= 30:
        status = "valid"
    elif score >= 70 and domain_age_days >= 90:
        status = "valid"
    elif score >= 60:
        status = "risky"
    else:
        status = "invalid"

    return score, status
