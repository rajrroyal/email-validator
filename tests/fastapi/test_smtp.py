from fastapi_service.services.smtp import smtp_probe


class DummySMTP:
    def __init__(self, host, timeout=10):
        self.host = host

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
    success, inbox, logs = smtp_probe("user@example.com", ["mx.example.com"])
    assert success is True
    assert inbox is True
    assert "mx.example.com" in logs


