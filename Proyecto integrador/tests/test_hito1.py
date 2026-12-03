"""Hito 1 · Contrato y mock.

Ocho pruebas HTTP sobre la API en memoria: casos felices, validación,
errores semánticos (404) y método no permitido (405).
"""


def test_01_crear_tablero_valido(cliente):
    """POST /api/tableros con datos válidos responde 201."""
    r = cliente.post(
        "/api/tableros",
        json={"nombre": "Proyecto integrador", "descripcion": "Curso DAB-2201"},
    )
    assert r.status_code == 201
    cuerpo = r.json()
    assert cuerpo["nombre"] == "Proyecto integrador"
    assert cuerpo["usuario_id"] == 1
    assert "id" in cuerpo


def test_02_crear_tablero_invalido(cliente):
    """POST /api/tableros con nombre vacío responde 422 (validación de Pydantic)."""
    r = cliente.post("/api/tableros", json={"nombre": "   "})
    assert r.status_code == 422


def test_03_listar_tableros(cliente):
    """GET /api/tableros responde 200 con la lista de los míos."""
    cliente.post("/api/tableros", json={"nombre": "Personal"})
    r = cliente.get("/api/tableros")
    assert r.status_code == 200
    assert isinstance(r.json(), list)
    assert len(r.json()) == 1
    assert r.json()[0]["nombre"] == "Personal"


def test_04_crear_tarea_valida(cliente):
    """POST /api/tableros/{id}/tareas responde 201 con estado por defecto."""
    tablero = cliente.post("/api/tableros", json={"nombre": "Personal"}).json()
    r = cliente.post(
        f"/api/tableros/{tablero['id']}/tareas",
        json={"titulo": "Comprar material"},
    )
    assert r.status_code == 201
    cuerpo = r.json()
    assert cuerpo["titulo"] == "Comprar material"
    assert cuerpo["estado"] == "pendiente"
    assert cuerpo["prioridad"] == "media"


def test_05_tarea_en_tablero_inexistente(cliente):
    """Crear una tarea en un tablero que no existe responde 404."""
    r = cliente.post("/api/tableros/999/tareas", json={"titulo": "Huérfana"})
    assert r.status_code == 404
    assert r.json()["detail"] == "Tablero no encontrado"


def test_06_eliminar_tarea(cliente):
    """DELETE /api/tareas/{id} responde 204 sin contenido."""
    tablero = cliente.post("/api/tableros", json={"nombre": "Personal"}).json()
    tarea = cliente.post(
        f"/api/tableros/{tablero['id']}/tareas", json={"titulo": "Borrar"}
    ).json()
    r = cliente.delete(f"/api/tareas/{tarea['id']}")
    assert r.status_code == 204
    assert r.content == b""


def test_07_obtener_tarea_eliminada(cliente):
    """Consultar una tarea eliminada responde 404."""
    tablero = cliente.post("/api/tableros", json={"nombre": "Personal"}).json()
    tarea = cliente.post(
        f"/api/tableros/{tablero['id']}/tareas", json={"titulo": "Efímera"}
    ).json()
    cliente.delete(f"/api/tareas/{tarea['id']}")
    r = cliente.get(f"/api/tareas/{tarea['id']}")
    assert r.status_code == 404
    assert r.json()["detail"] == "Tarea no encontrada"


def test_08_metodo_no_permitido(cliente):
    """DELETE sobre la colección de tableros no está definido: 405."""
    r = cliente.delete("/api/tableros")
    assert r.status_code == 405
