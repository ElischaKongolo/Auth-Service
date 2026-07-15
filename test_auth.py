"""
Run with: pytest test_auth.py -v

Uses a throwaway SQLite file so it doesn't touch your real app.db.
"""
import os
import sqlite3

import pytest
from fastapi.testclient import TestClient

TEST_DB = "test_app.db"


@pytest.fixture(scope="module")
def client():
    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)

    # Point the app at the test DB before importing it.
    import app.database as database
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker

    database.engine = create_engine(
        f"sqlite:///./{TEST_DB}", connect_args={"check_same_thread": False}
    )
    database.SessionLocal = sessionmaker(
        autocommit=False, autoflush=False, bind=database.engine
    )

    from app.main import app

    with TestClient(app) as c:
        yield c

    try:
        database.SessionLocal.close_all()
        database.engine.dispose()
    finally:
        if os.path.exists(TEST_DB):
            os.remove(TEST_DB)


def test_register(client):
    r = client.post("/auth/register", json={"email": "a@example.com", "password": "pass1234"})
    assert r.status_code == 201
    assert r.json()["email"] == "a@example.com"
    assert "hashed_password" not in r.json()  # never leak the hash


def test_register_duplicate_email_conflicts(client):
    r = client.post("/auth/register", json={"email": "a@example.com", "password": "pass1234"})
    assert r.status_code == 409


def test_protected_route_without_token_is_401(client):
    r = client.get("/users/me")
    assert r.status_code == 401


def test_login_wrong_password_is_401(client):
    r = client.post("/auth/login", data={"username": "a@example.com", "password": "nope"})
    assert r.status_code == 401


def test_login_success_and_access_protected_route(client):
    r = client.post("/auth/login", data={"username": "a@example.com", "password": "pass1234"})
    assert r.status_code == 200
    token = r.json()["access_token"]

    r2 = client.get("/users/me", headers={"Authorization": f"Bearer {token}"})
    assert r2.status_code == 200
    assert r2.json()["email"] == "a@example.com"


def test_protected_route_with_garbage_token_is_401(client):
    r = client.get("/users/me", headers={"Authorization": "Bearer not-a-real-token"})
    assert r.status_code == 401


def test_deactivated_user_gets_403_not_401(client):
    r = client.post("/auth/login", data={"username": "a@example.com", "password": "pass1234"})
    token = r.json()["access_token"]

    conn = sqlite3.connect(TEST_DB)
    conn.execute("UPDATE users SET is_active = 0 WHERE email = 'a@example.com'")
    conn.commit()
    conn.close()

    r2 = client.get("/users/me", headers={"Authorization": f"Bearer {token}"})
    assert r2.status_code == 403
