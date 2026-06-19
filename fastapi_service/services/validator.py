from dataclasses import dataclass, field
from typing import Callable

from . import catchall, disposable, dns, domain, providers, role, scoring, smtp, syntax, typo


@dataclass
class ValidationResult:
    email: str
    syntax_valid: bool
    mx_records: list[str] = field(default_factory=list)
    smtp_connect: bool = False
    inbox_exists: bool = False
    catch_all_detected: bool = False
    disposable: bool = False
    is_role_account: bool = False
    is_free_provider: bool = False
    domain_age_days: int = 0
    smtp_logs: str = ""
    deliverability_score: int = 0
    final_status: str = "invalid"
    warnings: list[str] = field(default_factory=list)
    typo_suggestion: str | None = None
    verification_inconclusive: bool = False


def _base_result(
    email: str,
    *,
    syntax_valid: bool = False,
    warnings: list[str] | None = None,
    **kwargs,
) -> ValidationResult:
    return ValidationResult(
        email=email,
        syntax_valid=syntax_valid,
        warnings=warnings or [],
        **kwargs,
    )


def validate_email_address(
    raw_email: str,
    db_disposable_checker: Callable[[str], bool] | None = None,
) -> ValidationResult:
    """Run the full email validation pipeline with early exits where required."""
    warnings: list[str] = []

    # 1. Syntax validation + normalization
    normalized, local_part, domain_name, syntax_valid = syntax.normalize_and_validate(raw_email)
    if not syntax_valid or not normalized or not local_part or not domain_name:
        return _base_result(raw_email.strip(), syntax_valid=False, final_status="invalid")

    # 2. Typo domain warning (non-blocking)
    typo_suggestion = typo.check_typo_domain(domain_name)
    if typo_suggestion:
        warnings.append(f"Possible typo: did you mean {local_part}@{typo_suggestion}?")

    # 3. Disposable email detection (blocking)
    is_disposable = disposable.is_disposable_domain(domain_name, db_disposable_checker)
    if is_disposable:
        return _base_result(
            normalized,
            syntax_valid=True,
            disposable=True,
            deliverability_score=0,
            final_status="disposable",
            warnings=warnings,
            typo_suggestion=typo_suggestion,
        )

    # 4. Role account detection (non-blocking)
    is_role = role.is_role_account(local_part)

    # 5. Free provider flag (informational)
    is_free = providers.is_free_provider(domain_name)

    # 6. DNS / MX lookup
    mx_records = dns.get_mx_records(domain_name)
    if not mx_records:
        return _base_result(
            normalized,
            syntax_valid=True,
            is_role_account=is_role,
            is_free_provider=is_free,
            final_status="invalid",
            warnings=warnings,
            typo_suggestion=typo_suggestion,
        )

    # 7. Provider policy warning (non-blocking)
    policy_warnings = providers.mx_policy_warnings(mx_records)
    warnings.extend(policy_warnings)

    # 8. SMTP mailbox probe (no email sent)
    smtp_connect, inbox_exists, smtp_logs, verification_inconclusive = smtp.smtp_probe(
        normalized, mx_records
    )

    catch_all_detected = False
    if not verification_inconclusive:
        catch_all_detected = catchall.detect_catch_all(
            domain_name,
            lambda probe_email: smtp.smtp_probe(probe_email, mx_records),
        )

    domain_age_days = domain.domain_age(domain_name)

    score, final_status = scoring.score_result(
        syntax_valid=True,
        mx_records=mx_records,
        smtp_connect=smtp_connect,
        inbox_exists=inbox_exists,
        catch_all=catch_all_detected,
        disposable=False,
        domain_age_days=domain_age_days,
        is_role_account=is_role,
        has_policy_warning=bool(policy_warnings),
        verification_inconclusive=verification_inconclusive,
    )

    return ValidationResult(
        email=normalized,
        syntax_valid=True,
        mx_records=mx_records,
        smtp_connect=smtp_connect,
        inbox_exists=inbox_exists,
        catch_all_detected=catch_all_detected,
        disposable=False,
        is_role_account=is_role,
        is_free_provider=is_free,
        domain_age_days=domain_age_days,
        smtp_logs=smtp_logs,
        deliverability_score=score,
        final_status=final_status,
        warnings=warnings,
        typo_suggestion=typo_suggestion,
        verification_inconclusive=verification_inconclusive,
    )
