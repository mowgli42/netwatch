"""Shared fixtures for Gherkin functional tests against the FastAPI prototype."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest
from starlette.testclient import TestClient

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "backend"))

from main import app  # noqa: E402


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


@pytest.fixture
def services_payload(client: TestClient):
    response = client.get("/api/services")
    assert response.status_code == 200
    return response.json()


@pytest.fixture
def netflow_payload(client: TestClient):
    response = client.get("/api/netflow", params={"range": "1h"})
    assert response.status_code == 200
    return response.json()


@pytest.fixture
def block_response(client: TestClient):
    holder: dict = {}

    def _post(ip: str, mode: str):
        response = client.post("/api/block", json={"ip": ip, "mode": mode, "accept": True})
        assert response.status_code == 200
        holder["body"] = response.json()
        return holder["body"]

    holder["post"] = _post
    return holder