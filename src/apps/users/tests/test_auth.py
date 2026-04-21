import pytest
from rest_framework.test import APIClient


@pytest.mark.django_db
def test_auth_register_login_me_flow():
    client = APIClient()
    register_payload = {"email": "user@example.com", "password": "StrongPass123!"}
    r = client.post("/api/auth/register/", register_payload, format="json")
    assert r.status_code == 201

    login = client.post("/api/auth/login/", register_payload, format="json")
    assert login.status_code == 200
    access = login.data["access"]
    refresh = login.data["refresh"]

    client.credentials(HTTP_AUTHORIZATION=f"Bearer {access}")
    me = client.get("/api/auth/me/")
    assert me.status_code == 200
    assert me.data["email"] == "user@example.com"

    logout = client.post("/api/auth/logout/", {"refresh": refresh}, format="json")
    assert logout.status_code == 200
