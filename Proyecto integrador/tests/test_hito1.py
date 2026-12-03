"""Ocho pruebas HTTP del contrato en memoria del Hito 1."""


def test_openapi_health_y_creacion_valida(client):
    contract = client.get("/openapi.json").json()
    assert contract["info"]["version"] in {"0.1.0", "0.2.0", "0.3.0"}
    assert client.get("/health").json() == {"status": "ok"}
    response = client.post("/api/tableros", json={"nombre": "Proyecto web"})
    assert response.status_code == 201
    assert response.json()["id"] == 1
    assert "TableroCreate" in contract["components"]["schemas"]


def test_tablero_invalido_devuelve_422_en_sobre_uniforme(client):
    response = client.post("/api/tableros", json={"nombre": "   "})
    assert response.status_code == 422
    assert response.json()["error"]["codigo"] == "VALIDACION"


def test_listar_tableros(client):
    client.post("/api/tableros", json={"nombre": "Plan académico"})
    response = client.get("/api/tableros")
    assert response.status_code == 200
    assert response.json()["tableros"][0]["nombre"] == "Plan académico"


def test_crear_tarea_valida(client):
    board = client.post("/api/tableros", json={"nombre": "Proyecto"}).json()
    response = client.post(
        f"/api/tableros/{board['id']}/tareas", json={"titulo": "Preparar API"}
    )
    assert response.status_code == 201
    assert response.json()["titulo"] == "Preparar API"


def test_tarea_en_tablero_inexistente_devuelve_404(client):
    response = client.post("/api/tableros/999/tareas", json={"titulo": "Imposible"})
    assert response.status_code == 404


def test_listar_tareas(client):
    board = client.post("/api/tableros", json={"nombre": "Proyecto"}).json()
    client.post(f"/api/tableros/{board['id']}/tareas", json={"titulo": "Escribir pruebas"})
    response = client.get(f"/api/tableros/{board['id']}/tareas")
    assert response.status_code == 200
    assert response.json()["tareas"][0]["titulo"] == "Escribir pruebas"


def test_eliminar_tarea_y_consultarla_devuelve_204_y_404(client):
    board = client.post("/api/tableros", json={"nombre": "Proyecto"}).json()
    task = client.post(
        f"/api/tableros/{board['id']}/tareas", json={"titulo": "Terminar"}
    ).json()
    assert client.delete(f"/api/tareas/{task['id']}").status_code == 204
    assert client.get(f"/api/tareas/{task['id']}").status_code == 404


def test_verbo_no_permitido_devuelve_405(client):
    response = client.patch("/api/tareas/1", json={"titulo": "Cambio"})
    assert response.status_code == 405
