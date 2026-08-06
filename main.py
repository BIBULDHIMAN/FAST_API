from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.v1.auth import router as auth_router
from api.v1.users import router as user_router
from db.database import database


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Verify MongoDB connectivity on startup."""
    # Startup: ping the database
    try:
        await database.command("ping")
        print("✓ MongoDB connected successfully")
    except Exception as e:
        print(f"✗ MongoDB connection failed: {e}")
    yield
    # Shutdown: nothing to clean up (motor handles connection pooling)


app = FastAPI(title="FastAPI App", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(user_router)


@app.get("/")
async def root():
    return {"message": "API is running successfully!xxcx"}