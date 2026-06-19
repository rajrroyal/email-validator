from functools import lru_cache
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "disposable_domains.txt"


@lru_cache(maxsize=1)
def _builtin_disposable_domains() -> frozenset[str]:
    domains: set[str] = set()
    if DATA_FILE.exists():
        for line in DATA_FILE.read_text(encoding="utf-8").splitlines():
            domain = line.strip().lower()
            if domain and not domain.startswith("#"):
                domains.add(domain)
    return frozenset(domains)


def _domain_suffixes(domain: str) -> list[str]:
    parts = domain.lower().strip().split(".")
    if len(parts) < 2:
        return [domain.lower()]
    return [".".join(parts[i:]) for i in range(len(parts) - 1)]


def is_disposable_domain(domain: str, db_checker=None) -> bool:
    """Check built-in list, optional DB, and parent domains for subdomains."""
    for candidate in _domain_suffixes(domain):
        if candidate in _builtin_disposable_domains():
            return True
        if db_checker and db_checker(candidate):
            return True
    return False
