from fastapi_service.services.syntax import is_syntax_valid


def test_valid_email():
    assert is_syntax_valid("test@example.com")


def test_invalid_email():
    assert not is_syntax_valid("bad-email")


