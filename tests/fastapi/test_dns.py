import dns.resolver

from fastapi_service.services.dns import get_mx_records


class DummyMX:
    def __init__(self, preference, exchange):
        self.preference = preference
        self.exchange = exchange


def test_get_mx_records_sorted(monkeypatch):
    def mock_resolve(domain, record_type):
        assert record_type == "MX"
        return [
            DummyMX(20, "mx2.example.com."),
            DummyMX(10, "mx1.example.com."),
        ]

    monkeypatch.setattr("dns.resolver.resolve", mock_resolve)
    records = get_mx_records("example.com")
    assert records == ["mx1.example.com", "mx2.example.com"]


def test_get_mx_records_a_fallback(monkeypatch):
    calls: list[str] = []

    def mock_resolve(domain, record_type):
        calls.append(record_type)
        if record_type == "MX":
            raise dns.resolver.NoAnswer()
        if record_type == "A":
            return ["203.0.113.1"]
        raise AssertionError(f"Unexpected record type {record_type}")

    monkeypatch.setattr("dns.resolver.resolve", mock_resolve)
    records = get_mx_records("example.com")
    assert records == ["example.com"]
    assert calls == ["MX", "A"]


def test_get_mx_records_nxdomain(monkeypatch):
    def mock_resolve(domain, record_type):
        raise dns.resolver.NXDOMAIN()

    monkeypatch.setattr("dns.resolver.resolve", mock_resolve)
    assert get_mx_records("missing.example") == []
