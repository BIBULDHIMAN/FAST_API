from db.database import users_collection


async def get_user_list() -> dict:
    """Fetch all users (public fields only)."""
    try:
        users = await users_collection.find(
            {}, {"name": 1, "email": 1}
        ).to_list(length=100)

        for user in users:
            user["id"] = str(user.pop("_id"))

        return {"success": True, "users": users}
    except Exception as e:
        return {"success": False, "message": str(e)}