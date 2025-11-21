from apps.validation.models import DisposableDomain


def load_domains(domains: list[str], source: str = "script"):
    for domain in domains:
        DisposableDomain.objects.update_or_create(domain=domain, defaults={"source": source})


