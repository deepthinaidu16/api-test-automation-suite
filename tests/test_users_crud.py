from utils.client import client


def test_list_users_page_2_returns_non_empty_list():
    response = client.get("/users", params={"page": 2})
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body["data"], list)
    assert len(body["data"]) > 0


def test_get_single_user_returns_matching_id():
    response = client.get("/users/2")
    assert response.status_code == 200
    assert response.json()["data"]["id"] == 2


def test_get_nonexistent_user_returns_404():
    response = client.get("/users/23")
    assert response.status_code == 404


def test_create_user_returns_201_with_echoed_fields():
    payload = {"name": "morpheus", "job": "leader"}
    response = client.post("/users", json=payload)
    assert response.status_code == 201
    body = response.json()
    assert body["name"] == payload["name"]
    assert body["job"] == payload["job"]
    assert "id" in body
    assert "createdAt" in body


def test_update_user_returns_200_with_updated_fields():
    payload = {"name": "morpheus", "job": "zion resident"}
    response = client.put("/users/2", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert body["name"] == payload["name"]
    assert body["job"] == payload["job"]
    assert "updatedAt" in body


def test_delete_user_returns_204():
    response = client.delete("/users/2")
    assert response.status_code == 204
