# FastAPI App

This repository contains a small FastAPI application backed by MongoDB.

## Prerequisites
- Python 3.10+ (or compatible)
- MongoDB running and accessible

## Quickstart

1. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

3. Create environment variables

Copy `.env.example` to `.env` and update values:

```bash
cp .env.example .env
# then edit .env to set real values
```

Required variables (see `.env.example`):

- `mongodb_url` — MongoDB connection string (e.g. `mongodb://localhost:27017`)
- `database_name` — database name for the app
- `hash_key` — key for password hashing
- `secret_key` — JWT secret
- `algorithm` (optional) — JWT algorithm (default `HS256`)
- `access_token_expire_minutes` (optional) — token expiry in minutes

4. Ensure MongoDB is running and reachable from the environment you set in `mongodb_url`.

5. Run the app (development):

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Visit:

- Health: `http://127.0.0.1:8000/`
- Docs: `http://127.0.0.1:8000/docs`

6. Run tests:

```bash
pytest -q
```

## Project files of interest
- `main.py` — FastAPI app and startup lifespan (pings MongoDB)
- `config.py` — pydantic settings; the app loads variables from `.env`
- `db/database.py` — Motor client and collections

## Notes
- The app uses `pydantic-settings` and will read `.env` placed at the project root.
- For production, use a process manager (systemd, Docker, or similar) and a secure `SECRET_KEY`.

If you want, I can also add a `Makefile` or a simple start script.
