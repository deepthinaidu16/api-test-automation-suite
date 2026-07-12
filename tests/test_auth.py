from utils.client import client

VALID_CREDENTIALS = {"email": "eve.holt@reqres.in", "password": "pistol"}


def test_login_with_valid_credentials_returns_token():
    response = client.post("/login", json=VALID_CREDENTIALS)
    assert response.status_code == 200
    body = response.json()
    assert "token" in body
    assert body["token"]


def test_login_missing_password_returns_400():
    response = client.post("/login", json={"email": "eve.holt@reqres.in"})
    assert response.status_code == 400
    assert "error" in response.json()


def test_register_with_valid_data_returns_id_and_token():
    response = client.post("/register", json=VALID_CREDENTIALS)
    assert response.status_code == 200
    body = response.json()
    assert "id" in body
    assert "token" in body


def test_register_missing_password_returns_400():
    response = client.post("/register", json={"email": "eve.holt@reqres.in"})
    assert response.status_code == 400
    assert "error" in response.json()


def test_token_can_be_used_as_bearer_auth_on_follow_up_request():
    login_response = client.post("/login", json=VALID_CREDENTIALS)
    assert login_response.status_code == 200
    token = login_response.json()["token"]

    follow_up = client.get("/users/2", headers={"Authorization": f"Bearer {token}"})
    assert follow_up.status_code == 200
    assert follow_up.json()["data"]["id"] == 2
