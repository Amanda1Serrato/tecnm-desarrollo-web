# Pantera: Tableros y Tareas · Hito 2

API REST acumulativa para administrar tableros y tareas, organizada en routers, servicios, repositorio en memoria y esquemas. El acceso usa registro, contraseñas con bcrypt, JWT y roles `user`/`admin`.

**Equipo:** Amanda Ideth Serrato Carmano, Orlando Tec Ciau y Eunice Esmeralda Uitzil Tuz

## Instalación y ejecución

Python 3.10 o posterior.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn src.main:app --reload --port 8000
```

Documentación: <http://127.0.0.1:8000/docs>. La base sigue siendo volátil en esta etapa.

## Rutas de autenticación y API

- `POST /api/registro`: crea cuenta con rol `user`.
- `POST /api/token`: valida credenciales y entrega JWT.
- `GET/POST /api/tableros`: listar o crear tableros propios; admin puede listar todos.
- `GET/POST /api/tableros/{id}/tareas`: listar o crear tareas con autorización por propietario.
- `GET/DELETE /api/tareas/{id}`: consultar o borrar tareas autorizadas.
- `GET /health`: estado del servicio.

Las pruebas correspondientes están en `tests/test_hito1.py` y `tests/test_hito2.py`.
