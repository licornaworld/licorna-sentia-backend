import datetime

import pytest
from apps.users.models import User
from rest_framework.test import APIClient


@pytest.mark.django_db
def test_profile_ownership_enforced():
    user1 = User.objects.create_user(email="u1@example.com", password="StrongPass123!")
    user2 = User.objects.create_user(email="u2@example.com", password="StrongPass123!")

    client = APIClient()
    client.force_authenticate(user=user1)
    create = client.post("/api/parent-profiles/", {"display_name": "Mom"}, format="json")
    assert create.status_code == 201
    profile_id = create.data["id"]

    client.force_authenticate(user=user2)
    detail = client.get(f"/api/parent-profiles/{profile_id}/")
    assert detail.status_code == 404

    child = client.post(
        "/api/child-profiles/",
        {"first_name": "Kid", "birth_date": datetime.date(2020, 1, 1).isoformat()},
        format="json",
    )
    assert child.status_code == 201
