import os
from datetime import datetime

import uvicorn
from fastapi import Depends, FastAPI

from .deps import authenticate_key
from .schemas import EmailValidationPayload, EmailValidationResponse
from .services import catchall, dns, scoring, smtp, syntax, domain

app = FastAPI(title="Email Validation Engine", version="1.0.0")


@app.get("/health")
async def health():
    return {"status": "ok", "timestamp": datetime.utcnow().isoformat()}


@app.post("/validate-email", response_model=EmailValidationResponse)
async def validate_email(payload: EmailValidationPayload, _: bool = Depends(authenticate_key)):
    syntax_valid = syntax.is_syntax_valid(payload.email)
    domain_name = payload.email.split("@")[1]
    mx_records = dns.get_mx_records(domain_name)
    smtp_connect, inbox_exists, smtp_logs = smtp.smtp_probe(payload.email, mx_records)
    catch_all_detected = catchall.detect_catch_all(
        domain_name,
        lambda email: smtp.smtp_probe(email, mx_records),
    )
    disposable = domain_name.endswith("tempmail.com")
    domain_age_days = domain.domain_age(domain_name)
    score, final_status = scoring.score_result(
        syntax_valid,
        mx_records,
        smtp_connect,
        inbox_exists,
        catch_all_detected,
        disposable,
    )
    return EmailValidationResponse(
        syntax_valid=syntax_valid,
        mx_records=mx_records,
        smtp_connect=smtp_connect,
        inbox_exists=inbox_exists,
        catch_all_detected=catch_all_detected,
        disposable=disposable,
        domain_age_days=domain_age_days,
        smtp_logs=smtp_logs,
        deliverability_score=score,
        final_status=final_status,
    )


if __name__ == "__main__":
    uvicorn.run(
        "fastapi_service.main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000)),
        reload=os.getenv("DEBUG", "0") == "1",
    )


