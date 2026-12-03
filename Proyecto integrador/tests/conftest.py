import pytest
from fastapi.testclient import TestClient

from src.almacen.memoria import almacen
from src.main import app


@pytest.fixture()
def cliente() -> TestClient:
    """Cliente HTTP con el almacén vacío al inicio de cada prueba."""
    almacen.reiniciar()
    return TestClient(app)
