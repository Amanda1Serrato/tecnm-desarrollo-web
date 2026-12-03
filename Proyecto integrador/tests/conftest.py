import pytest
from fastapi.testclient import TestClient

from src.core.security import hash_password
from src.main import app
from src.repositories.memory import repository


@pytest.fixture
def client():
    repository.reset()
    with TestClient(app) as test_client:
        user = repository.crear_usuario("alice", hash_password("password123"))
        from src.core.security import create_token
        test_client.headers["Authorization"] = f"Bearer {create_token(user.id, user.rol)}"
        yield test_client
