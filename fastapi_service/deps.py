import os

import logging

from fastapi import Header, HTTPException, status


API_SHARED_SECRET = os.getenv("API_SHARED_SECRET", "shared-secret")
logger = logging.getLogger("email_validator.deps")


def authenticate_key(x_api_secret: str | None = Header(default=None, alias="X-API-Secret")):
    logger.debug("Incoming X-API-Secret header present=%s", bool(x_api_secret))
    if x_api_secret != API_SHARED_SECRET:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid shared secret")
    return True


