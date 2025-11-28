import os
from datetime import datetime
from typing import Optional

import uvicorn
from fastapi import Depends, FastAPI, Request, HTTPException, status

from .deps import authenticate_key
from .schemas import (
    EmailValidationPayload,
    EmailValidationResponse,
    PublicValidationRequest,
    PublicValidationResponse,
)
from .services import catchall, dns, scoring, smtp, syntax, domain
from .django_setup import (
    check_daily_limit,
    create_validation_request,
    update_validation_request_status,
    is_disposable_domain,
)

app = FastAPI(title="Email Validation Engine", version="1.0.0")


@app.get("/health")
async def health():
    return {"status": "ok", "timestamp": datetime.utcnow().isoformat()}


@app.post("/validate-email", response_model=EmailValidationResponse)
async def validate_email(payload: EmailValidationPayload, _: bool = Depends(authenticate_key)):
    """Internal endpoint for validation (requires shared secret)."""
    syntax_valid = syntax.is_syntax_valid(payload.email)
    domain_name = payload.email.split("@")[1]
    mx_records = dns.get_mx_records(domain_name)
    smtp_connect, inbox_exists, smtp_logs = smtp.smtp_probe(payload.email, mx_records)
    catch_all_detected = catchall.detect_catch_all(
        domain_name,
        lambda email: smtp.smtp_probe(email, mx_records),
    )
    disposable = is_disposable_domain(domain_name)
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


@app.post("/validate", response_model=PublicValidationResponse)
async def validate_public(request: PublicValidationRequest, http_request: Request):
    """
    Public endpoint for email validation with daily limit enforcement.
    No authentication required - uses IP-based or user-based limits.
    """
    email = request.email.strip()
    if not email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email is required"
        )
    
    # Get client IP
    client_ip = http_request.client.host if http_request.client else "0.0.0.0"
    # Check for forwarded IP (if behind proxy)
    forwarded_for = http_request.headers.get("X-Forwarded-For")
    if forwarded_for:
        client_ip = forwarded_for.split(",")[0].strip()
    
    # For now, no user authentication - just IP-based limits
    # TODO: Add JWT/user authentication if needed
    user_id = None
    
    # Check daily limit
    used, remaining = check_daily_limit(user_id, client_ip)
    
    if remaining <= 0:
        return PublicValidationResponse(
            success=False,
            remaining=0,
            error="Daily limit reached. Please come back tomorrow."
        )
    
    # Create validation request
    validation_req = create_validation_request(
        email=email,
        ip_address=client_ip,
        user_id=user_id,
        source="api",
    )
    
    try:
        # Perform validation
        syntax_valid = syntax.is_syntax_valid(email)
        domain_name = email.split("@")[1]
        mx_records = dns.get_mx_records(domain_name)
        smtp_connect, inbox_exists, smtp_logs = smtp.smtp_probe(email, mx_records)
        catch_all_detected = catchall.detect_catch_all(
            domain_name,
            lambda e: smtp.smtp_probe(e, mx_records),
        )
        disposable = is_disposable_domain(domain_name)
        domain_age_days = domain.domain_age(domain_name)
        score, final_status = scoring.score_result(
            syntax_valid,
            mx_records,
            smtp_connect,
            inbox_exists,
            catch_all_detected,
            disposable,
        )
        
        result = EmailValidationResponse(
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
        
        # Update request status
        update_validation_request_status(validation_req.id, "completed")
        
        # Recompute remaining
        used += 1
        remaining = max(DAILY_LIMIT - used, 0)
        
        return PublicValidationResponse(
            success=True,
            result=result,
            remaining=remaining,
        )
    except Exception as e:
        update_validation_request_status(validation_req.id, "failed")
        return PublicValidationResponse(
            success=False,
            remaining=remaining,
            error=f"Validation error: {str(e)}"
        )


if __name__ == "__main__":
    uvicorn.run(
        "fastapi_service.main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000)),
        reload=os.getenv("DEBUG", "0") == "1",
    )


