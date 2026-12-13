import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt import PyJWKClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from src.db.psr_database import get_db
from src.db.tables import User

from src.config.settings import KEYCLOAK_CLIENT_ID, KEYCLOAK_ISSUER, KEYCLOAK_JWKS_URL


jwks_client = PyJWKClient(KEYCLOAK_JWKS_URL)
bearer = HTTPBearer()

def get_current_user(
        creds: HTTPAuthorizationCredentials = Depends(bearer),
        db: Session = Depends(get_db)
) -> User:
    token = creds.credentials
    try:
        key = jwks_client.get_signing_key_from_jwt(token).key
        payload = jwt.decode(
            token, key, algorithms=["RS256"], issuer=KEYCLOAK_ISSUER,
            options={"verify_aud": False}
        )
    except jwt.PyJWTError as e:
        raise HTTPException(status_code=401, detail=f"Invalid token: {e}")

    if payload.get("azp") != KEYCLOAK_CLIENT_ID:
        raise HTTPException(status_code=403, detail=f"Token is not for the application: {KEYCLOAK_CLIENT_ID}")

    user = db.scalar(select(User).where(User.keycloak_id == payload["sub"]))
    if user is None:
        user = User(
            keycloak_id=payload["sub"],
            username=payload.get("preferred_username", ""),
            email=payload.get("email"),
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    return user