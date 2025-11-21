from fastapi_service.services.dns import get_mx_records


class DummyAnswer:
    def __init__(self, exchange):
        self.exchange = exchange


def test_get_mx_records(monkeypatch):
    def mock_resolve(domain, record_type):
        assert record_type == "MX"
        return [DummyAnswer("mx1.example.com."), DummyAnswer("mx2.example.com.")]

    monkeypatch.setattr("dns.resolver.resolve", mock_resolve)
    records = get_mx_records("example.com")
    assert records == ["mx1.example.com", "mx2.example.com"]


