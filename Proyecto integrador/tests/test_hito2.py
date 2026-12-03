"""Diez pruebas de capas, registro, JWT y autorización del Hito 2."""

from src.core.security import create_token, hash_password
from src.repositories.memory import repository


def test_registro_no_expone_hash_ni_permite_elegir_rol(client):
    response = client.post("/api/registro", json={"usuario": "newuser", "password": "clave-segura-123", "rol": "admin"})
    assert response.status_code == 201
    assert response.json()["rol"] == "user"
    assert "password_hash" not in response.json()


def test_registro_duplicado_devuelve_409(client):
    client.post("/api/registro", json={"usuario": "newuser", "password": "clave-segura-123"})
    assert client.post("/api/registro", json={"usuario": "newuser", "password": "clave-segura-123"}).status_code == 409


def test_login_correcto_entrega_jwt(client):
    response = client.post("/api/token", json={"usuario": "alice", "password": "password123"})
    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"


def test_login_incorrecto_devuelve_401(client):
    assert client.post("/api/token", json={"usuario": "alice", "password": "incorrecta"}).status_code == 401


def test_ruta_protegida_acepta_jwt(client):
    assert client.get("/api/tableros").status_code == 200


def test_ruta_protegida_rechaza_sin_token(client):
    client.headers.pop("Authorization")
    assert client.get("/api/tableros").status_code == 401


def test_ruta_protegida_rechaza_token_alterado(client):
    client.headers["Authorization"] = "Bearer token.alterado.invalido"
    assert client.get("/api/tableros").status_code == 401


def test_propietario_puede_eliminar_su_tarea(client):
    board = client.post("/api/tableros", json={"nombre": "Propio"}).json()
    task = client.post(f"/api/tableros/{board['id']}/tareas", json={"titulo": "Borrar"}).json()
    assert client.delete(f"/api/tareas/{task['id']}").status_code == 204


def test_otro_usuario_no_accede_al_tablero(client):
    other = repository.crear_usuario("other", hash_password("other-password"))
    board = client.post("/api/tableros", json={"nombre": "Privado"}).json()
    client.headers["Authorization"] = f"Bearer {create_token(other.id, other.rol)}"
    assert client.get(f"/api/tableros/{board['id']}/tareas").status_code == 403


def test_admin_puede_listar_tableros_de_otros(client):
    board = client.post("/api/tableros", json={"nombre": "Visible"}).json()
    admin = repository.crear_usuario("admin", hash_password("admin-password"), "admin")
    client.headers["Authorization"] = f"Bearer {create_token(admin.id, admin.rol)}"
    assert board["id"] in [item["id"] for item in client.get("/api/tableros").json()["tableros"]]
