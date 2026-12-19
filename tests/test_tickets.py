from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_create_ticket():
    payload = {
        "title": "Can not login",
        "description": "I am getting an error during login",
        "priority": "high"

    }
    response = client.post("/tickets", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Can not login"
    assert data["priority"] == "high"
    assert data["status"] == "open"
    assert isinstance(data["id"],int)
    assert "created_at" in data

def test_create_ticket_default_priority():
    payload = {"title": "Change my email", "description": "Please update my email"}
    response = client.post("/tickets", json=payload)
    assert response.status_code == 201
    assert response.json()["priority"] == "medium"


def test_title_too_short():
    payload = {"title": "Hi", "description": "Some long description"}
    response = client.post("/tickets", json=payload)
    assert response.status_code == 422


def test_description_required():
    response = client.post("/tickets", json={"title": "Valid title"})
    assert response.status_code == 422

def test_list_tickets():
    client.post("/tickets", json={"title": "List me", "description": "Some description"})
    response = client.get("/tickets")
    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_get_ticket_by_id():
    created = client.post(
        "/tickets", json={"title": "Find me", "description": "Some description"}
    ).json()
    response = client.get(f"/tickets/{created['id']}")
    assert response.status_code == 200
    assert response.json()["title"] == "Find me"


def test_get_ticket_not_found():
    response = client.get("/tickets/999999")
    assert response.status_code == 404

def test_invalid_priority_rejected():
    payload = {
        "title": "Valid title",
        "description": "Some description",
        "priority": "banana",
    }
    response = client.post("/tickets", json=payload)
    assert response.status_code == 422


def test_filter_by_status():
    client.post("/tickets", json={"title": "Open one", "description": "Some description"})
    response = client.get("/tickets", params={"status": "open"})
    assert response.status_code == 200
    for ticket in response.json():
        assert ticket["status"] == "open"


def test_filter_returns_empty_for_other_status():
    response = client.get("/tickets", params={"status": "closed"})
    assert response.status_code == 200
    assert response.json() == []


def test_invalid_status_filter():
    response = client.get("/tickets", params={"status": "banana"})
    assert response.status_code == 422