from fastapi import APIRouter, Depends

from src.auth.keycloak import get_current_user
from src.db.tables import User

router = APIRouter(tags=["users"])

@router.get("/me")
def me(user: User = Depends(get_current_user)):
    return {"id":user.id, "username":user.username, "email":user.email}