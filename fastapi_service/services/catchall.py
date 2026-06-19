import random
import string


def random_address(domain: str) -> str:
    prefix = "".join(random.choices(string.ascii_lowercase + string.digits, k=12))
    return f"{prefix}@{domain}"


def detect_catch_all(domain: str, smtp_tester) -> bool:
    fake_email = random_address(domain)
    _connected, inbox_exists, _, _inconclusive = smtp_tester(fake_email)
    return inbox_exists


