from pydantic import BaseModel, EmailStr
from typing import List, Optional


class EmailValidationPayload(BaseModel):
    email: EmailStr
    ip: str
    request_id: int | None = None


class EmailValidationResponse(BaseModel):
    syntax_valid: bool
    mx_records: List[str]
    smtp_connect: bool
    inbox_exists: bool
    catch_all_detected: bool
    disposable: bool
    domain_age_days: int
    smtp_logs: str
    deliverability_score: int
    final_status: str


class PublicValidationRequest(BaseModel):
    email: EmailStr


class PublicValidationResponse(BaseModel):
    success: bool
    result: Optional[EmailValidationResponse] = None
    remaining: int
    error: Optional[str] = None


class AuthRequest(BaseModel):
    email: EmailStr
    password: str
    name: Optional[str] = None


class AuthResponse(BaseModel):
    success: bool
    message: str
