from fastapi import APIRouter
from fastapi.responses import JSONResponse

from schema.auth import SignupRequest, SignupResponse, SigninRequest, SigninResponse
from service.auth_service import signup as create_user, sign_in

router = APIRouter(prefix="/v1", tags=["auth"])


@router.post("/signup", response_model=SignupResponse)
async def signup(user: SignupRequest):
    result = await create_user(user.name, user.email, user.password)

    if result.get("success"):
        return result

    return JSONResponse(
        status_code=400,
        content={"success": False, "message": result["message"]},
    )


@router.post("/sign-in", response_model=SigninResponse)
async def signin(user: SigninRequest):
    result = await sign_in(user.email, user.password)

    if result.get("success"):
        return result

    return JSONResponse(
        status_code=401,
        content={"success": False, "message": result["message"]},
    )
