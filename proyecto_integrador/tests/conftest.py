import pytest
from fastapi.testclient import TestClient

from src.main import STORE, app


@pytest.fixture
def client():
    STORE["tableros"].clear()
    STORE["tareas"].clear()
    STORE["next_tablero"] = 1
    STORE["next_tarea"] = 1
    with TestClient(app) as test_client:
        yield test_client
