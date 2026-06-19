from fastapi_service.services.syntax import is_syntax_valid, normalize_and_validate


def test_valid_email():
    assert is_syntax_valid("test@example.com")


def test_invalid_email():
    assert not is_syntax_valid("bad-email")


def test_normalize_lowercases_domain():
    normalized, local, domain, valid = normalize_and_validate("  Test@EXAMPLE.COM  ")
    assert valid
    assert normalized == "Test@example.com"
    assert local == "Test"
    assert domain == "example.com"
