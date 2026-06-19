from pydantic import BaseModel, EmailStr
from typing import List, Optional


class EmailValidationPayload(BaseModel):
    email: EmailStr
    ip: str
    request_id: int | None = None


class EmailValidationResponse(BaseModel):
    email: str
    syntax_valid: bool
    mx_records: List[str]
    smtp_connect: bool
    inbox_exists: bool
    catch_all_detected: bool
    disposable: bool
    is_role_account: bool = False
    is_free_provider: bool = False
    domain_age_days: int
    smtp_logs: str
    deliverability_score: int
    final_status: str
    warnings: List[str] = []
    typo_suggestion: Optional[str] = None
    verification_inconclusive: bool = False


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


class ContactRequest(BaseModel):
    name: str
    email: EmailStr
    message: str
    subject: Optional[str] = ""


class ContactResponse(BaseModel):
    success: bool
    message: str

