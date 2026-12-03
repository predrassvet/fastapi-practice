import pytest
import db
from db import add_task_to_db, init_db
from fastapi.testclient import TestClient
from main import app

def test_create_task(tmp_path, monkeypatch):
    database = tmp_path / "task.db"
    monkeypatch.setattr(db, "DB_PATH", database)
    init_db()
    client = TestClient(app)
    response = client.post("/tasks", json={"name" : "Танец", "deadline" : "2021-12-04"})
    assert response.status_code == 200
    tasks_response = client.get("/tasks")
    tasks = tasks_response.json()
    assert len(tasks) == 1
    assert "Танец" == tasks[0]["name"]

def test_get_missing_task(tmp_path, monkeypatch):
    database = tmp_path / "task.db"
    monkeypatch.setattr(db, "DB_PATH", database)
    init_db()
    client = TestClient(app)
    response = client.get("/tasks/999")
    assert response.status_code == 404