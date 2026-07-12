import sys
import types

import pytest
from fastapi.testclient import TestClient

fake_module = types.ModuleType("backend.services.rag_service")

class RAGService:
    def ask(self, question):
        return {
            "question": question,
            "answer": "This is a fake answer for testing.",
            "sources": [],
        }

fake_module.RAGService = RAGService
sys.modules["backend.services.rag_service"] = fake_module

from backend.app import app


@pytest.mark.parametrize(
    "method,path,payload",
    [
        ("GET", "/api/health", None),
        ("POST", "/api/login", {"email": "x@example.com", "password": "secret"}),
        ("POST", "/api/register", {"name": "Tester", "email": "x@example.com", "password": "secret"}),
    ],
)
def test_api_prefixed_routes_are_available(method, path, payload):
    client = TestClient(app)
    response = client.request(method, path, json=payload)
    assert response.status_code != 404, f"Expected {path} to be registered"
