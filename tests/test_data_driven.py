import pytest

from utils.client import client

EXISTING_USER_IDS = [1, 2, 3, 10, 12]
NONEXISTENT_USER_IDS = [13, 23, 50, 999]

VALID_CREATE_PAYLOADS = [
    {"name": "morpheus", "job": "leader"},
    {"name": "neo", "job": "the one"},
    {"name": "trinity", "job": "hacker"},
]


@pytest.mark.parametrize("user_id", EXISTING_USER_IDS)
def test_get_existing_user_returns_200(user_id):
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["data"]["id"] == user_id


@pytest.mark.parametrize("user_id", NONEXISTENT_USER_IDS)
def test_get_nonexistent_user_returns_404(user_id):
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 404


@pytest.mark.parametrize("payload", VALID_CREATE_PAYLOADS)
def test_create_user_with_various_payloads_returns_201(payload):
    response = client.post("/users", json=payload)
    assert response.status_code == 201
    body = response.json()
    assert body["name"] == payload["name"]
    assert body["job"] == payload["job"]


def test_create_user_with_missing_job_still_succeeds():
    # reqres accepts partial payloads; only the supplied fields are echoed back.
    response = client.post("/users", json={"name": "morpheus"})
    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "morpheus"
    assert "job" not in body


def test_create_user_with_empty_body_still_returns_201():
    response = client.post("/users", json={})
    assert response.status_code == 201
    body = response.json()
    assert "id" in body
    assert "createdAt" in body


@pytest.mark.parametrize("invalid_id", ["abc", "!!", "1.5", "true"])
def test_get_user_with_invalid_id_type_returns_404(invalid_id):
    response = client.get(f"/users/{invalid_id}")
    assert response.status_code == 404
