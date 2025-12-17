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


def test_scoring_disposable_always_invalid():
    """Test that disposable emails are always marked as invalid, regardless of other checks."""
    score, status = score_result(True, ["mx.example.com"], True, True, False, True, 365)
    assert score == 0
    assert status == "invalid"
    
    # Even with perfect technical checks, disposable = invalid
    score2, status2 = score_result(True, ["mx.example.com"], True, True, False, True, 1000)
    assert score2 == 0
    assert status2 == "invalid"


def test_scoring_new_domain_penalty():
    """Test that new domains (< 30 days) get penalized."""
    # New domain (5 days old) - should be penalized
    score_new, status_new = score_result(True, ["mx.example.com"], True, True, False, False, 5)
    # Established domain (365 days old) - no penalty
    score_old, status_old = score_result(True, ["mx.example.com"], True, True, False, False, 365)
    
    assert score_new < score_old
    # New domains with catch-all should be invalid
    score_new_catchall, status_new_catchall = score_result(True, ["mx.example.com"], True, True, True, False, 5)
    assert status_new_catchall == "invalid"


def test_scoring_no_mx_records():
    """Test that emails without MX records are invalid."""
    score, status = score_result(True, [], False, False, False, False, 365)
    assert status == "invalid"


def test_scoring_no_smtp_connect():
    """Test that emails without SMTP connectivity are invalid."""
    score, status = score_result(True, ["mx.example.com"], False, False, False, False, 365)
    assert status == "invalid"


def test_scoring_no_inbox():
    """Test that emails without existing inbox are invalid."""
    score, status = score_result(True, ["mx.example.com"], True, False, False, False, 365)
    assert status == "invalid"


def test_scoring_catch_all_penalty():
    """Test that catch-all domains get penalized."""
    score_catchall, status_catchall = score_result(True, ["mx.example.com"], True, True, True, False, 365)
    score_no_catchall, status_no_catchall = score_result(True, ["mx.example.com"], True, True, False, False, 365)
    
    assert score_catchall < score_no_catchall


