from pathlib import Path

from django.db import transaction

from apps.validation.models import DisposableDomain, DomainReputation

DISPOSABLE_BLOCKLIST = (
    Path(__file__).resolve().parent.parent.parent
    / "fastapi_service"
    / "data"
    / "disposable_domains.txt"
)

TRUSTED_PROVIDER_REPUTATION: dict[str, tuple[int, float]] = {
    "gmail.com": (95, 0.01),
    "googlemail.com": (95, 0.01),
    "outlook.com": (93, 0.02),
    "hotmail.com": (92, 0.02),
    "live.com": (92, 0.02),
    "msn.com": (90, 0.02),
    "yahoo.com": (90, 0.03),
    "yahoo.co.uk": (90, 0.03),
    "yahoo.co.in": (90, 0.03),
    "ymail.com": (90, 0.03),
    "icloud.com": (94, 0.01),
    "me.com": (94, 0.01),
    "mac.com": (94, 0.01),
    "aol.com": (88, 0.04),
    "protonmail.com": (91, 0.02),
    "proton.me": (91, 0.02),
    "pm.me": (91, 0.02),
    "zoho.com": (89, 0.03),
    "mail.com": (85, 0.05),
    "gmx.com": (86, 0.04),
    "gmx.net": (86, 0.04),
    "yandex.com": (87, 0.04),
    "yandex.ru": (87, 0.04),
}

DISPOSABLE_REPUTATION = (5, 0.90)


def _read_disposable_domains() -> list[str]:
    if not DISPOSABLE_BLOCKLIST.exists():
        raise FileNotFoundError(f"Disposable blocklist not found: {DISPOSABLE_BLOCKLIST}")

    domains: list[str] = []
    seen: set[str] = set()
    for line in DISPOSABLE_BLOCKLIST.read_text(encoding="utf-8").splitlines():
        domain = line.strip().lower()
        if not domain or domain.startswith("#") or domain in seen:
            continue
        seen.add(domain)
        domains.append(domain)
    return domains


def seed_disposable_domains(source: str = "blocklist") -> int:
    """Insert disposable domains from the built-in blocklist."""
    domains = _read_disposable_domains()
    existing = set(DisposableDomain.objects.values_list("domain", flat=True))
    to_create = [
        DisposableDomain(domain=domain, source=source)
        for domain in domains
        if domain not in existing
    ]

    created = 0
    batch_size = 500
    for start in range(0, len(to_create), batch_size):
        batch = to_create[start : start + batch_size]
        DisposableDomain.objects.bulk_create(batch, ignore_conflicts=True)
        created += len(batch)

    return created


def seed_domain_reputation() -> tuple[int, int]:
    """Seed reputation scores for trusted providers and disposable domains."""
    trusted_created = 0
    disposable_created = 0

    for domain, (score, bounce_rate) in TRUSTED_PROVIDER_REPUTATION.items():
        _, created = DomainReputation.objects.update_or_create(
            domain=domain,
            defaults={"score": score, "bounce_rate": bounce_rate},
        )
        if created:
            trusted_created += 1

    domains = _read_disposable_domains()
    existing = set(DomainReputation.objects.values_list("domain", flat=True))
    to_create = [
        DomainReputation(
            domain=domain,
            score=DISPOSABLE_REPUTATION[0],
            bounce_rate=DISPOSABLE_REPUTATION[1],
        )
        for domain in domains
        if domain not in existing
    ]

    batch_size = 500
    for start in range(0, len(to_create), batch_size):
        batch = to_create[start : start + batch_size]
        DomainReputation.objects.bulk_create(batch, ignore_conflicts=True)
        disposable_created += len(batch)

    return trusted_created, disposable_created


@transaction.atomic
def seed_validation_data() -> dict[str, int]:
    disposable_created = seed_disposable_domains()
    trusted_created, disposable_reputation_created = seed_domain_reputation()
    return {
        "disposable_domains_created": disposable_created,
        "trusted_reputation_created": trusted_created,
        "disposable_reputation_created": disposable_reputation_created,
        "disposable_domains_total": DisposableDomain.objects.count(),
        "domain_reputation_total": DomainReputation.objects.count(),
    }
