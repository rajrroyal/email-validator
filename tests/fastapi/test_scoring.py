from fastapi_service.services.scoring import score_result


def test_scoring_valid():
    score, status = score_result(True, ["mx"], True, True, False, False)
    assert score >= 80
    assert status == "valid"


def test_scoring_invalid():
    score, status = score_result(False, [], False, False, True, True)
    assert score < 60
    assert status == "invalid"


