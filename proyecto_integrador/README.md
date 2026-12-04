# Pantera: Tableros y Tareas · Hito 1

Prototipo HTTP en memoria para administrar tableros y tareas relacionadas.

**Equipo:** Amanda Ideth Serrato Carmano, Orlando Tec Ciau y Eunice Esmeralda Uitzil Tuz

**Dominio:** Tablero → Tarea

**Etapa:** contrato y mock; sin autenticación real ni base de datos.

## Requisitos y ejecución

Python 3.10 o posterior.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn src.main:app --reload --port 8000
```

Abre <http://127.0.0.1:8000/docs> para Swagger o <http://127.0.0.1:8000/health> para el estado.

## Pruebas del Hito 1

```powershell
python -m pytest -q tests/test_hito1.py
```

Son ocho pruebas HTTP de creación/listado de tableros y tareas, validación, 404, eliminación y 405.

## Rutas

| Método | Ruta | Función |
| :--- | :--- | :--- |
| GET | `/health` | Salud |
| GET/POST | `/api/tableros` | Listar/crear tableros |
| GET/POST | `/api/tableros/{id}/tareas` | Listar/crear tareas |
| GET/DELETE | `/api/tareas/{id}` | Consultar/eliminar tareas |

El almacenamiento se pierde al reiniciar; la autenticación y la persistencia se añaden en los hitos siguientes.
