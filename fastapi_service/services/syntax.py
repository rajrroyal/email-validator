from email_validator import EmailNotValidError, validate_email


def is_syntax_valid(address: str) -> bool:
    try:
        validate_email(address, check_deliverability=False)
        return True
    except EmailNotValidError:
        return False


