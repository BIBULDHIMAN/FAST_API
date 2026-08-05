from pydantic import BaseModel, EmailStr


class UserResponse(BaseModel):
    """Public user data — never includes password."""

    id: str
    name: str
    email: EmailStr
