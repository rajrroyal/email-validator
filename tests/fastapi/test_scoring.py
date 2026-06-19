from fastapi_service.services.scoring import score_result


def test_scoring_valid():
    """Test that valid emails with established domains get 'valid' status."""
    score, status = score_result(True, ["mx.example.com"], True, True, False, False, 365)
    assert score >= 80
    assert status == "valid"


def test_scoring_invalid_syntax():
    """Test that emails with invalid syntax are marked invalid."""
    score, status = score_result(False, [], False, False, True, False, 365)
    assert status == "invalid"


def test_scoring_disposable_status():
    """Disposable emails stop with status 'disposable'."""
    score, status = score_result(True, ["mx.example.com"], True, True, False, True, 365)
    assert score == 0
    assert status == "disposable"


def test_scoring_new_domain_penalty():
    """Test that new domains (< 30 days) get penalized."""
    score_new, status_new = score_result(True, ["mx.example.com"], True, True, False, False, 5)
    score_old, status_old = score_result(True, ["mx.example.com"], True, True, False, False, 365)

    assert score_new < score_old
    score_new_catchall, status_new_catchall = score_result(
        True, ["mx.example.com"], True, True, True, False, 5
    )
    assert status_new_catchall == "invalid"


def test_scoring_no_mx_records():
    """Test that emails without MX records are invalid."""
    score, status = score_result(True, [], False, False, False, False, 365)
    assert status == "invalid"


def test_scoring_no_smtp_connect():
    """MX without SMTP connectivity should be risky, not invalid."""
    score, status = score_result(True, ["mx.example.com"], False, False, False, False, 365)
    assert status == "risky"
    assert score >= 50


def test_scoring_verification_inconclusive():
    score, status = score_result(
        True,
        ["mx.example.com"],
        False,
        False,
        False,
        False,
        365,
        is_role_account=True,
        verification_inconclusive=True,
    )
    assert status == "risky"
    assert score >= 50

    score_valid, status_valid = score_result(
        True,
        ["mx.gmail.com"],
        False,
        False,
        False,
        False,
        365,
        has_policy_warning=True,
        verification_inconclusive=True,
    )
    assert status_valid == "valid"
    assert score_valid >= 75


def test_scoring_no_inbox():
    """Test that emails without existing inbox are invalid."""
    score, status = score_result(True, ["mx.example.com"], True, False, False, False, 365)
    assert status == "invalid"


def test_scoring_catch_all_penalty():
    """Test that catch-all domains get penalized."""
    score_catchall, _ = score_result(True, ["mx.example.com"], True, True, True, False, 365)
    score_no_catchall, _ = score_result(True, ["mx.example.com"], True, True, False, False, 365)
    assert score_catchall < score_no_catchall


def test_scoring_role_account_risky():
    """Role accounts that pass SMTP should be marked risky."""
    score, status = score_result(
        True, ["mx.example.com"], True, True, False, False, 365, is_role_account=True
    )
    assert status == "risky"


def test_scoring_policy_warning_risky():
    """Provider policy masking should reduce confidence to risky."""
    score, status = score_result(
        True,
        ["gmail-smtp-in.l.google.com"],
        True,
        True,
        False,
        False,
        365,
        has_policy_warning=True,
    )
    assert status == "risky"
