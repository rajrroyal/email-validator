from fastapi_service.services.disposable import is_disposable_domain
from fastapi_service.services.validator import validate_email_address


def test_builtin_disposable_domain():
    assert is_disposable_domain("mailinator.com") is True


def test_disposable_subdomain():
    assert is_disposable_domain("mail.mailinator.com") is True


def test_non_disposable_domain():
    assert is_disposable_domain("example.com") is False


def test_validator_disposable_stops_early(monkeypatch):
    result = validate_email_address("user@yopmail.com")
    assert result.final_status == "disposable"
    assert result.disposable is True
    assert result.mx_records == []


def test_validator_invalid_syntax():
    result = validate_email_address("not-an-email")
    assert result.final_status == "invalid"
    assert result.syntax_valid is False


def test_validator_typo_warning(monkeypatch):
    monkeypatch.setattr(
        "fastapi_service.services.validator.dns.get_mx_records",
        lambda _domain: ["mx.gmail.com"],
    )
    monkeypatch.setattr(
        "fastapi_service.services.validator.smtp.smtp_probe",
        lambda *_args, **_kwargs: (True, True, "ok", False),
    )
    monkeypatch.setattr(
        "fastapi_service.services.validator.catchall.detect_catch_all",
        lambda *_args, **_kwargs: False,
    )
    monkeypatch.setattr(
        "fastapi_service.services.validator.domain.domain_age",
        lambda _domain: 365,
    )

    result = validate_email_address("user@gmial.com")
    assert result.typo_suggestion == "gmail.com"
    assert any("Possible typo" in warning for warning in result.warnings)


def test_validator_role_account(monkeypatch):
    monkeypatch.setattr(
        "fastapi_service.services.validator.dns.get_mx_records",
        lambda _domain: ["mx.example.com"],
    )
    monkeypatch.setattr(
        "fastapi_service.services.validator.smtp.smtp_probe",
        lambda *_args, **_kwargs: (True, True, "ok", False),
    )
    monkeypatch.setattr(
        "fastapi_service.services.validator.catchall.detect_catch_all",
        lambda *_args, **_kwargs: False,
    )
    monkeypatch.setattr(
        "fastapi_service.services.validator.domain.domain_age",
        lambda _domain: 365,
    )

    result = validate_email_address("support@example.com")
    assert result.is_role_account is True
    assert result.final_status == "risky"
