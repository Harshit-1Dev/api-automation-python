from utils.api_client import create_user

def test_create_user():
    payload = {
        "name": "Test User",
        "email": "test@example.com"
    }
    response = create_user(payload)
    assert response.status_code == 201
    assert response.json()["name"] == "Test User"
