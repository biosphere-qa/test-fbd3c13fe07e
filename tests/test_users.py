import pytest
from app import app, USERS


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        # Reset users before each test
        USERS.clear()
        USERS.extend([
            {"id": 1, "name": "Alice", "email": "alice@example.com"},
            {"id": 2, "name": "Bob", "email": "bob@example.com"},
        ])
        yield client


def test_get_users(client):
    resp = client.get("/users")
    assert resp.status_code == 200
    data = resp.get_json()
    assert len(data) == 2
    assert data[0]["name"] == "Alice"
    assert data[1]["name"] == "Bob"


def test_get_user_by_id(client):
    resp = client.get("/users/1")
    assert resp.status_code == 200
    assert resp.get_json()["name"] == "Alice"


def test_get_user_not_found(client):
    resp = client.get("/users/999")
    assert resp.status_code == 404


def test_create_user(client):
    resp = client.post("/users", json={"name": "Charlie", "email": "charlie@example.com"})
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["name"] == "Charlie"
    assert data["email"] == "charlie@example.com"
    assert "id" in data

    # Verify it shows up in the list
    resp = client.get("/users")
    assert len(resp.get_json()) == 3


def test_create_user_missing_fields(client):
    resp = client.post("/users", json={"name": "NoEmail"})
    assert resp.status_code == 400
