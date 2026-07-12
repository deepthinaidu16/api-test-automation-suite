from utils.client import client


def test_get_users_page_1_returns_200():
    response = client.get("/users", params={"page": 1})
    assert response.status_code == 200
