import smtplib
import socket


def smtp_probe(email: str, mx_records: list[str]) -> tuple[bool, bool, str]:
    if not mx_records:
        return False, False, "No MX records"
    logs = []
    for host in mx_records:
        try:
            server = smtplib.SMTP(host, timeout=10)
            server.helo("validator.example.com")
            server.mail("noreply@example.com")
            code, message = server.rcpt(email)
            server.quit()
            logs.append(f"{host}: {code} {message.decode() if isinstance(message, bytes) else message}")
            if code == 250:
                return True, True, "\n".join(logs)
        except (smtplib.SMTPException, socket.error) as exc:
            logs.append(f"{host}: {exc}")
    return False, False, "\n".join(logs)


