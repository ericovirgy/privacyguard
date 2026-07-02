"""
test_api.py — Testes de integração da API com o TestClient do FastAPI.

Usa uma base de dados SQLite temporária para não sujar a de desenvolvimento.
"""
from __future__ import annotations

import os

# BD de teste isolada — definir ANTES de importar a app
os.environ["DATABASE_URL"] = "sqlite:///./test_privacyguard.db"

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c
    # limpeza da BD de teste
    if os.path.exists("test_privacyguard.db"):
        os.remove("test_privacyguard.db")


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_ropa_lifecycle(client):
    payload = {
        "name": "Newsletter CNE",
        "purpose": "Envio de comunicações institucionais",
        "legal_basis": "consentimento",
        "data_categories": "nome, email",
        "retention": "até revogação do consentimento",
        "controller": "Corpo Nacional de Escutas",
    }
    r = client.post("/ropa/", json=payload)
    assert r.status_code == 201
    activity_id = r.json()["id"]

    r = client.get("/ropa/")
    assert any(a["id"] == activity_id for a in r.json())

    r = client.delete(f"/ropa/{activity_id}")
    assert r.status_code == 204


def test_dsar_deadline(client):
    r = client.post("/dsar/", json={
        "subject_email": "titular@example.com",
        "request_type": "access",
        "notes": "Pedido de acesso aos dados",
    })
    assert r.status_code == 201
    body = r.json()
    # o prazo legal é 30 dias — days_remaining deve rondar 29-30
    assert 28 <= body["days_remaining"] <= 30
    assert body["status"] == "received"

    dsar_id = body["id"]
    r = client.patch(f"/dsar/{dsar_id}", json={"status": "completed"})
    assert r.json()["status"] == "completed"


def test_breach_mock(client):
    # sem HIBP_API_KEY o serviço corre em mock (determinístico)
    r = client.post("/breach/check", json={"account": "user@example.com"})
    assert r.status_code == 200
    body = r.json()
    assert body["source"].startswith("mock")
    assert isinstance(body["breaches"], list)

    # o histórico deve ter registado a verificação
    r = client.get("/breach/history")
    assert len(r.json()) >= 1
