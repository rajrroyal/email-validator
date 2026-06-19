import os
from datetime import datetime
from typing import Optional

import uvicorn
from fastapi import Depends, FastAPI, Request, HTTPException, status
from fastapi.concurrency import run_in_threadpool
from fastapi.middleware.cors import CORSMiddleware

from .deps import authenticate_key
from .schemas import (
    EmailValidationPayload,
    EmailValidationResponse,
    PublicValidationRequest,
    PublicValidationResponse,
    AuthRequest,
    AuthResponse,
    ContactRequest,
    ContactResponse,
)
from .services.validator import validate_email_address
from .django_setup import (
    check_daily_limit,
    create_validation_request,
    update_validation_request_status,
    is_disposable_domain,
    DAILY_LIMIT,
    create_user_account,
    authenticate_user,
    create_contact_submission,
)

app = FastAPI(title="Email Validation Engine", version="1.0.0")

# CORS for frontend (React dev on localhost:3000, etc.)
allowed_origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    os.getenv("FRONTEND_ORIGIN", "").rstrip("/"),
]
allowed_origins = [o for o in allowed_origins if o]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins or ["*"],
    allow_credentials=True,
    allow_methods=["POST", "OPTIONS"],
    allow_headers=["*"],
)


def _to_response(result) -> EmailValidationResponse:
    return EmailValidationResponse(
        email=result.email,
        syntax_valid=result.syntax_valid,
        mx_records=result.mx_records,
        smtp_connect=result.smtp_connect,
        inbox_exists=result.inbox_exists,
        catch_all_detected=result.catch_all_detected,
        disposable=result.disposable,
        is_role_account=result.is_role_account,
        is_free_provider=result.is_free_provider,
        domain_age_days=result.domain_age_days,
        smtp_logs=result.smtp_logs,
        deliverability_score=result.deliverability_score,
        final_status=result.final_status,
        warnings=result.warnings,
        typo_suggestion=result.typo_suggestion,
        verification_inconclusive=result.verification_inconclusive,
    )


async def _run_validation(email: str):
    return await run_in_threadpool(
        validate_email_address,
        email,
        is_disposable_domain,
    )


@app.get("/health")
async def health():
    return {"status": "ok", "timestamp": datetime.utcnow().isoformat()}


@app.post("/validate-email", response_model=EmailValidationResponse)
async def validate_email(payload: EmailValidationPayload, _: bool = Depends(authenticate_key)):
    """Internal endpoint for validation (requires shared secret)."""
    result = await _run_validation(payload.email)
    return _to_response(result)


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
    
    # Check daily limit (Django ORM - must run in threadpool)
    used, remaining = await run_in_threadpool(check_daily_limit, user_id, client_ip)
    
    if remaining <= 0:
        return PublicValidationResponse(
            success=False,
            remaining=0,
            error="Daily limit reached. Please come back tomorrow."
        )
    
    # Create validation request (Django ORM)
    validation_req = await run_in_threadpool(
        create_validation_request,
        email,
        client_ip,
        user_id,
        "api",
    )
    
    try:
        result = await _run_validation(email)
        response = _to_response(result)
        
        # Update request status
        await run_in_threadpool(update_validation_request_status, validation_req.id, "completed")
        
        # Recompute remaining
        used += 1
        remaining = max(DAILY_LIMIT - used, 0)
        
        return PublicValidationResponse(
            success=True,
            result=response,
            remaining=remaining,
        )
    except Exception as e:
        await run_in_threadpool(update_validation_request_status, validation_req.id, "failed")
        return PublicValidationResponse(
            success=False,
            remaining=remaining,
            error=f"Validation error: {str(e)}"
        )


@app.post("/auth/signup", response_model=AuthResponse)
async def signup(payload: AuthRequest):
    """
    Create a Django user account via FastAPI.
    """
    try:
        await run_in_threadpool(
            create_user_account,
            payload.email,
            payload.password,
            payload.name,
        )
        return AuthResponse(success=True, message="Account created successfully.")
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Signup failed.")


@app.post("/auth/login", response_model=AuthResponse)
async def login(payload: AuthRequest):
    """
    Validate email/password against Django auth.
    """
    user = await run_in_threadpool(authenticate_user, payload.email, payload.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid email or password.")
    return AuthResponse(success=True, message="Login successful.")


@app.post("/contact", response_model=ContactResponse)
async def contact(payload: ContactRequest, http_request: Request):
    """Save a contact form submission."""
    name = payload.name.strip()
    message = payload.message.strip()

    if not name:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Name is required.")
    if not message:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Message is required.")
    if len(message) > 5000:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Message is too long.")

    client_ip = http_request.client.host if http_request.client else "0.0.0.0"
    forwarded_for = http_request.headers.get("X-Forwarded-For")
    if forwarded_for:
        client_ip = forwarded_for.split(",")[0].strip()

    try:
        await run_in_threadpool(
            create_contact_submission,
            name,
            payload.email,
            message,
            payload.subject or "",
            client_ip,
        )
        return ContactResponse(success=True, message="Thanks for reaching out. We will get back to you soon.")
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not submit your message. Please try again.",
        )


if __name__ == "__main__":
    uvicorn.run(
        "fastapi_service.main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000)),
        reload=os.getenv("DEBUG", "0") == "1",
    )
