import smtplib

from fastapi_service.services.smtp import smtp_probe


class DummySMTP:
    def __init__(self, host, port=25, timeout=10):
        self.host = host

    def ehlo(self, *_):
        return 250, "ok"

    def helo(self, *_):
        return 250, "ok"

    def mail(self, *_):
        return 250, "ok"

    def rcpt(self, *_):
        return 250, b"OK"

    def quit(self):
        return


def test_smtp_probe(monkeypatch):
    monkeypatch.setattr("smtplib.SMTP", DummySMTP)
    success, inbox, logs, inconclusive = smtp_probe("user@example.com", ["mx.example.com"])
    assert success is True
    assert inbox is True
    assert inconclusive is False
    assert "mx.example.com" in logs


def test_smtp_probe_rejected(monkeypatch):
    class RejectSMTP(DummySMTP):
        def rcpt(self, *_):
            return 550, b"User unknown"

    monkeypatch.setattr("smtplib.SMTP", RejectSMTP)
    success, inbox, logs, inconclusive = smtp_probe("user@example.com", ["mx.example.com"])
    assert success is True
    assert inbox is False
    assert inconclusive is False
    assert "550" in logs


def test_smtp_probe_policy_block(monkeypatch):
    class PolicyBlockSMTP:
        def __init__(self, host, port=25, timeout=10):
            self.host = host

        def ehlo(self, *_):
            raise smtplib.SMTPConnectError(
                550,
                b"5.7.1 We have identified an unusual number of invalid recipients",
            )

        def quit(self):
            return

    monkeypatch.setattr("smtplib.SMTP", PolicyBlockSMTP)
    success, inbox, logs, inconclusive = smtp_probe("info@example.com", ["mx.example.com"])
    assert inbox is False
    assert inconclusive is True
