from db.database import users_collection
from utils.security import hash_password, verify_password
from utils.jwt import create_access_token


async def signup(name: str, email: str, password: str) -> dict:
    """Register a new user. Returns a result dict with success status."""
    try:
        user_exists = await users_collection.find_one({"email": email})
        if user_exists:
            return {"success": False, "message": "Email already exists"}

        password_hash = hash_password(password)

        new_user = {
            "name": name,
            "email": email,
            "password": password_hash,
        }
        await users_collection.insert_one(new_user)

        return {"success": True, "message": "User created"}
    except Exception as e:
        return {"success": False, "message": str(e)}


async def sign_in(email: str, password: str) -> dict:
    """Authenticate a user and return an access token on success."""
    try:
        user = await users_collection.find_one(
            {"email": email}, {"name": 1, "email": 1, "password": 1}
        )
        if not user:
            return {"success": False, "message": "User not found"}

        # Verify the password
        if not verify_password(password, user["password"]):
            return {"success": False, "message": "Incorrect password"}

        # Build safe user dict (strip password before returning)
        safe_user = {
            "id": str(user["_id"]),
            "name": user["name"],
            "email": user["email"],
        }

        # Create an access token
        access_token = create_access_token(data={"sub": user["email"]})

        return {
            "success": True,
            "message": "Sign in successful",
            "user": safe_user,
            "access_token": access_token,
        }
    except Exception as e:
        return {"success": False, "message": str(e)}