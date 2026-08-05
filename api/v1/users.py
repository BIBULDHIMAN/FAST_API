from fastapi import APIRouter, Depends

from service.user_service import get_user_list
from utils.security import get_current_user

router = APIRouter(prefix="/v1", tags=["users"])


@router.get("/users")
async def get_users(current_user: str | None = Depends(get_current_user)):
    result = await get_user_list()

    if result.get("success"):
        return result

    return {"success": False, "message": result.get("message", "Failed to fetch users")}