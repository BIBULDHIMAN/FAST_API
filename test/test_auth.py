from fastapi.testclient import TestClient

from main import app


def test_home_returns_api_running():
    client = TestClient(app)

    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "API is running"


def test_signup_creates_user_when_email_is_new():
    client = TestClient(app)

    response = client.post(
        "/v1/signup",
        json={"name": "Dobby", "email": "dobby@example.com", "password": "secret123"},
    )

    assert response.status_code == 200
    assert response.json()["success"] is True
    assert response.json()["message"] == "User created"


def test_signup_rejects_existing_email():
    client = TestClient(app)

    first = client.post(
        "/v1/signup",
        json={"name": "Dobby", "email": "dobby@example.com", "password": "secret123"},
    )
    second = client.post(
        "/v1/signup",
        json={"name": "Another", "email": "dobby@example.com", "password": "other"},
    )

    assert first.status_code == 200
    assert second.status_code == 400
    assert second.json()["message"] == "Email already exists"
