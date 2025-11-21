def score_result(
    syntax_valid: bool,
    mx_records: list[str],
    smtp_connect: bool,
    inbox_exists: bool,
    catch_all: bool,
    disposable: bool,
) -> tuple[int, str]:
    score = 0
    if syntax_valid:
        score += 20
    if mx_records:
        score += 20
    if smtp_connect:
        score += 25
    if inbox_exists:
        score += 25
    if not catch_all:
        score += 5
    if not disposable:
        score += 5

    if score >= 80:
        status = "valid"
    elif score >= 60:
        status = "risky"
    else:
        status = "invalid"
    return score, status


