import pytest
from fastapi.testclient import TestClient

from src.main import app
from src.repositories import reiniciar_repositorios


@pytest.fixture(autouse=True)
def datos_limpios():
    """Vacía los repositorios antes de cada prueba."""
    reiniciar_repositorios()
    yield


@pytest.fixture()
def cliente() -> TestClient:
    return TestClient(app)


@pytest.fixture()
def encabezados(cliente) -> dict:
    """Usuario `amanda` registrado y logueado; devuelve sus encabezados con JWT."""
    r = cliente.post(
        "/api/registro", json={"usuario": "amanda", "password": "secreta123"}
    )
    assert r.status_code == 201, r.text
    r = cliente.post(
        "/api/token", json={"usuario": "amanda", "password": "secreta123"}
    )
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


@pytest.fixture()
def encabezados_admin(cliente) -> dict:
    """Usuario administrador `root`; devuelve sus encabezados con JWT."""
    from src.core.security import hash_password
    from src.repositories import usuario_repositorio

    if usuario_repositorio.obtener_por_nombre("root") is None:
        usuario_repositorio.crear("root", hash_password("admin123"), rol="admin")
    r = cliente.post("/api/token", json={"usuario": "root", "password": "admin123"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


def registrar_y_token(cliente, usuario: str, password: str = "clave123") -> dict:
    """Ayudante para las pruebas: registra un usuario y devuelve sus encabezados."""
    r = cliente.post(
        "/api/registro", json={"usuario": usuario, "password": password}
    )
    assert r.status_code == 201, r.text
    r = cliente.post("/api/token", json={"usuario": usuario, "password": password})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}
