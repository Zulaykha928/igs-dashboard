import os
from dotenv import load_dotenv

load_dotenv()


from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def get_token():
    response = client.post(
        "/token",
        data={
            "grant_type": "password",
            "username": "admin",
            "password": os.environ["DEMO_PASSWORD"]
        }
    )
    assert response.status_code == 200
    return response.json()["access_token"]


def test_login():
    token = get_token()
    assert token is not None


def test_invalid_login():
    response = client.post(
        "/token",
        data={
            "grant_type": "password",
            "username": "wronguser",
            "password": "wrongpassword"
        }
    )
    assert response.status_code == 401


def test_unauthorized_access():
    response = client.get("/tracts/")
    assert response.status_code == 401


def test_get_all_tracts():
    token = get_token()
    response = client.get(
        "/tracts/",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert len(response.json()) >= 10


def test_get_single_tract():
    token = get_token()
    response = client.get(
        "/tracts/06037102107",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["census_tract"] == "06037102107"


def test_tract_not_found():
    token = get_token()
    response = client.get(
        "/tracts/00000000000",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 404