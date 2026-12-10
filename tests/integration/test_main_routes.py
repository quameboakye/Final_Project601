from datetime import datetime
from types import SimpleNamespace
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from app.auth.dependencies import get_current_active_user
from app.database import get_db
from app.main import app
from app.models.user import User


@pytest.fixture
def route_client(db_session, test_user):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_current_active_user] = lambda: test_user

    with TestClient(app) as client:
        yield client

    app.dependency_overrides.clear()


def register_payload(username=None, email=None):
    identifier = uuid4().hex[:12]
    return {
        "first_name": "Route",
        "last_name": "Tester",
        "email": email or f"route_{identifier}@example.com",
        "username": username or f"route_{identifier}",
        "password": "SecurePass123!",
        "confirm_password": "SecurePass123!"
    }


def create_calculation(client, calculation_type="addition", inputs=None):
    response = client.post(
        "/calculations",
        json={
            "type": calculation_type,
            "inputs": inputs or [10, 5]
        }
    )
    assert response.status_code == 201
    return response.json()


def test_health_endpoint(route_client):
    response = route_client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.parametrize(
    "path",
    [
        "/",
        "/login",
        "/register",
        "/dashboard",
        "/dashboard/view/test-id",
        "/dashboard/edit/test-id"
    ]
)
def test_html_pages(route_client, path):
    response = route_client.get(path)
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]


def test_static_file(route_client):
    response = route_client.get("/static/css/style.css")
    assert response.status_code == 200


def test_register_user(route_client):
    response = route_client.post("/auth/register", json=register_payload())
    assert response.status_code == 201
    assert response.json()["is_active"] is True
    assert response.json()["is_verified"] is False


def test_register_duplicate_user(route_client, test_user):
    response = route_client.post(
        "/auth/register",
        json=register_payload(
            username=test_user.username,
            email=f"duplicate_{uuid4().hex[:12]}@example.com"
        )
    )
    assert response.status_code == 400


def test_register_invalid_password_confirmation(route_client):
    payload = register_payload()
    payload["confirm_password"] = "DifferentPass123!"
    response = route_client.post("/auth/register", json=payload)
    assert response.status_code == 422


def test_json_login_success(route_client):
    payload = register_payload()
    registration = route_client.post("/auth/register", json=payload)
    assert registration.status_code == 201

    response = route_client.post(
        "/auth/login",
        json={
            "username": payload["username"],
            "password": payload["password"]
        }
    )

    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert response.json()["username"] == payload["username"]


def test_json_login_invalid_credentials(route_client):
    response = route_client.post(
        "/auth/login",
        json={
            "username": "missing_user",
            "password": "SecurePass123!"
        }
    )
    assert response.status_code == 401


def test_form_login_success(route_client):
    payload = register_payload()
    registration = route_client.post("/auth/register", json=payload)
    assert registration.status_code == 201

    response = route_client.post(
        "/auth/token",
        data={
            "username": payload["username"],
            "password": payload["password"]
        }
    )

    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert response.json()["access_token"]


def test_form_login_invalid_credentials(route_client):
    response = route_client.post(
        "/auth/token",
        data={
            "username": "missing_user",
            "password": "SecurePass123!"
        }
    )
    assert response.status_code == 401


def test_json_login_naive_expiration(route_client, db_session, monkeypatch):
    payload = register_payload()
    registration = route_client.post("/auth/register", json=payload)
    assert registration.status_code == 201

    user = db_session.query(User).filter(
        User.username == payload["username"]
    ).first()

    monkeypatch.setattr(
        User,
        "authenticate",
        lambda *args: {
            "access_token": "access-token",
            "refresh_token": "refresh-token",
            "expires_at": datetime(2026, 1, 1),
            "user": user
        }
    )

    response = route_client.post(
        "/auth/login",
        json={
            "username": payload["username"],
            "password": payload["password"]
        }
    )

    assert response.status_code == 200
    assert response.json()["expires_at"].endswith(("Z", "+00:00"))


def test_json_login_missing_expiration(route_client, db_session, monkeypatch):
    payload = register_payload()
    registration = route_client.post("/auth/register", json=payload)
    assert registration.status_code == 201

    user = db_session.query(User).filter(
        User.username == payload["username"]
    ).first()

    monkeypatch.setattr(
        User,
        "authenticate",
        lambda *args: {
            "access_token": "access-token",
            "refresh_token": "refresh-token",
            "expires_at": None,
            "user": user
        }
    )

    response = route_client.post(
        "/auth/login",
        json={
            "username": payload["username"],
            "password": payload["password"]
        }
    )

    assert response.status_code == 200


def test_create_calculation(route_client):
    calculation = create_calculation(route_client)
    assert calculation["result"] == 15


def test_create_exponentiation_calculation(route_client):
    calculation = create_calculation(
        route_client,
        "exponentiation",
        [2, 3]
    )
    assert calculation["result"] == 8


def test_create_calculation_invalid_result(route_client):
    response = route_client.post(
        "/calculations",
        json={
            "type": "exponentiation",
            "inputs": [-2, 0.5]
        }
    )
    assert response.status_code == 400


def test_list_calculations(route_client):
    create_calculation(route_client)
    response = route_client.get("/calculations")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_calculation(route_client):
    calculation = create_calculation(route_client)
    response = route_client.get(f"/calculations/{calculation['id']}")
    assert response.status_code == 200
    assert response.json()["id"] == calculation["id"]


def test_get_calculation_invalid_id(route_client):
    response = route_client.get("/calculations/not-a-uuid")
    assert response.status_code == 400


def test_get_calculation_not_found(route_client):
    response = route_client.get(f"/calculations/{uuid4()}")
    assert response.status_code == 404


def test_update_calculation(route_client):
    calculation = create_calculation(route_client)
    response = route_client.put(
        f"/calculations/{calculation['id']}",
        json={"inputs": [20, 10]}
    )
    assert response.status_code == 200
    assert response.json()["result"] == 30


def test_update_calculation_without_inputs(route_client):
    calculation = create_calculation(route_client)
    response = route_client.put(
        f"/calculations/{calculation['id']}",
        json={}
    )
    assert response.status_code == 200
    assert response.json()["result"] == 15


def test_update_calculation_invalid_id(route_client):
    response = route_client.put(
        "/calculations/not-a-uuid",
        json={"inputs": [20, 10]}
    )
    assert response.status_code == 400


def test_update_calculation_not_found(route_client):
    response = route_client.put(
        f"/calculations/{uuid4()}",
        json={"inputs": [20, 10]}
    )
    assert response.status_code == 404


def test_update_calculation_invalid_result(route_client):
    calculation = create_calculation(
        route_client,
        "exponentiation",
        [2, 3]
    )
    response = route_client.put(
        f"/calculations/{calculation['id']}",
        json={"inputs": [-2, 0.5]}
    )
    assert response.status_code == 400


def test_delete_calculation(route_client):
    calculation = create_calculation(route_client)
    response = route_client.delete(
        f"/calculations/{calculation['id']}"
    )
    assert response.status_code == 204


def test_delete_calculation_invalid_id(route_client):
    response = route_client.delete("/calculations/not-a-uuid")
    assert response.status_code == 400


def test_delete_calculation_not_found(route_client):
    response = route_client.delete(f"/calculations/{uuid4()}")
    assert response.status_code == 404
