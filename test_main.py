import pytest
import db
from db import add_task_to_db, init_db, get_connection
from fastapi.testclient import TestClient
from main import app
import psycopg
import os

@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("PG_DBNAME", "fastapi_practice_test")
    init_db()
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("TRUNCATE tasks RESTART IDENTITY;")
    client = TestClient(app)
    return client

def test_create_task(client):
    response = client.post("/tasks", json={"name" : "Танец", "deadline" : "2021-12-04"})
    assert response.status_code == 200
    tasks_response = client.get("/tasks")
    tasks = tasks_response.json()
    assert len(tasks) == 1
    assert "Танец" == tasks[0]["name"]

def test_get_missing_task(client):
    response = client.get("/tasks/999")
    assert response.status_code == 404