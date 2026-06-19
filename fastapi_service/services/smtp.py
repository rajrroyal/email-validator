import smtplib
import socket


ACCEPTED_RCPT_CODES = {250, 251}
REJECTED_RCPT_CODES = {550, 551, 552, 553, 554}
TEMPORARY_RCPT_CODES = {450, 451, 452}

POLICY_BLOCK_MARKERS = (
    "unusual number",
    "rate limit",
    "rate-limit",
    "too many",
    "policy",
    "blocked",
    "block list",
    "try again later",
    "temporarily rejected",
    "access denied",
    "relay access denied",
    "service unavailable",
)

MAILBOX_REJECT_MARKERS = (
    "user unknown",
    "mailbox unavailable",
    "recipient rejected",
    "does not exist",
    "no such user",
    "invalid recipient",
    "unknown user",
    "unknown address",
    "address rejected",
    "5.1.1",
    "5.5.0",
    "550 5.1",
)


def _message_text(value) -> str:
    if isinstance(value, (tuple, list)):
        parts = [_message_text(part) for part in value]
        return " ".join(parts)
    if isinstance(value, bytes):
        return value.decode(errors="replace")
    return str(value)


def _is_policy_block(text: str) -> bool:
    lower = text.lower()
    if any(marker in lower for marker in POLICY_BLOCK_MARKERS):
        return True
    return "5.7." in lower and not any(marker in lower for marker in MAILBOX_REJECT_MARKERS)


def _is_mailbox_rejection(code: int, text: str) -> bool:
    if code not in REJECTED_RCPT_CODES:
        return False
    lower = text.lower()
    return any(marker in lower for marker in MAILBOX_REJECT_MARKERS)


def smtp_probe(email: str, mx_records: list[str]) -> tuple[bool, bool, str, bool]:
    """
    Probe mailbox existence via SMTP RCPT TO (no message is sent).
    Returns (smtp_connect, inbox_exists, logs, verification_inconclusive).
    """
    if not mx_records:
        return False, False, "No MX records", False

    logs: list[str] = []
    connected = False
    inbox_exists = False
    mailbox_rejected = False
    inconclusive = False

    for host in mx_records:
        server = None
        try:
            server = smtplib.SMTP(host, 25, timeout=10)
            server.ehlo("mailmerit.com")
            server.mail("probe@mailmerit.com")
            code, message = server.rcpt(email)
            connected = True
            msg_text = _message_text(message)
            logs.append(f"{host}: RCPT {code} {msg_text}")

            if code in ACCEPTED_RCPT_CODES:
                inbox_exists = True
                server.quit()
                return True, True, "\n".join(logs), False

            if _is_mailbox_rejection(code, msg_text):
                mailbox_rejected = True
                server.quit()
                continue

            if code in REJECTED_RCPT_CODES and _is_policy_block(msg_text):
                inconclusive = True
                server.quit()
                continue

            if code in REJECTED_RCPT_CODES:
                inconclusive = True
                server.quit()
                continue

            if code in TEMPORARY_RCPT_CODES:
                inconclusive = True
                server.quit()
                continue

            server.quit()
        except (smtplib.SMTPConnectError, smtplib.SMTPServerDisconnected) as exc:
            text = _message_text(exc)
            logs.append(f"{host}: {text}")
            if _is_policy_block(text):
                inconclusive = True
            if server is not None:
                try:
                    server.quit()
                except Exception:
                    pass
        except (smtplib.SMTPException, socket.error, OSError) as exc:
            text = _message_text(exc)
            logs.append(f"{host}: {text}")
            if _is_policy_block(text):
                inconclusive = True
            if server is not None:
                try:
                    server.quit()
                except Exception:
                    pass

    if inbox_exists:
        return True, True, "\n".join(logs), False

    if mailbox_rejected and not inconclusive:
        return True, False, "\n".join(logs), False

    if connected and not inbox_exists and not mailbox_rejected:
        inconclusive = True

    if not connected and mx_records:
        inconclusive = True

    return connected, False, "\n".join(logs) or "SMTP connection failed", inconclusive
