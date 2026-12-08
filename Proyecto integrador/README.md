# Proyecto Integrador · Tablero → Tarea

**Curso:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Equipo:** Amanda Serrato y [Nombre 2]  
**Dominio elegido:** Tablero → Tarea  
**Repositorio:** https://github.com/Amanda1Serrato/tecnm-desarrollo-web  
**Docente:** MCC. Iván Márquez Larios (`ijmarquezl`)

> Guía oficial del proyecto: [`GUIA.md`](GUIA.md)

---

## 1. ¿Qué resuelve

Las personas con varias asignaturas y compromisos anotan sus pendientes en listas dispersas (notas, chats, papel) y no ven de un vistazo qué está pendiente, en curso o terminado, ni qué es urgente. **Tablero → Tarea** permite crear tableros personales (por curso, trabajo o vida) y dentro de ellos tareas con estado, prioridad y fecha límite. Está pensada para estudiantes y cualquier persona que quiera organizar pendientes sin depender de datos externos.

## 2. Alcance

- Entidad principal: **Tablero** (`id`, `nombre`, `descripcion`, `usuario_id`)
- Entidad secundaria: **Tarea** (`id`, `tablero_id`, `titulo`, `estado`, `prioridad`, `fecha_limite`)
- Usuario: registro, login y rol `user`/`admin`
- Interfaz: una SPA con login, listas, formularios y eliminar *(Hito 4)*
- Despliegue: Dockerfile reproducible y variables de entorno documentadas *(Hito 4)*
- Fuera de alcance: pagos, chat, notificaciones, apps móviles, APIs externas, terceras entidades y frameworks de frontend

## 3. Stack

- Backend: Python 3.10+ con FastAPI, Pydantic v2
- Base de datos: SQLite con SQLAlchemy 2.x *(Hito 3)*; hasta el Hito 2 los datos viven en memoria
- ORM / migraciones: SQLAlchemy + Alembic *(Hito 3)*
- Frontend: HTML, CSS y JavaScript vanilla *(Hito 4)*
- Pruebas: `pytest` + `httpx`

## 4. Cómo ejecutarlo

### Variables de entorno

Copia `.env.example` a `.env` y completa:

```
DATABASE_URL=sqlite:///proyecto.db
SECRET_KEY=cambia-esta-clave
ENTORNO=dev
PORT=8000
```

`SECRET_KEY` debe ser un valor aleatorio privado; genéralo con
`python -c "import secrets; print(secrets.token_urlsafe(48))"`.
`.env` y `proyecto.db` están en `.gitignore` y nunca se suben (tampoco entran a la imagen Docker).

### Instalación

```
python -m venv .venv
source .venv/bin/activate       # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Base de datos *(Hito 3)*

```
alembic upgrade head
```

### Servidor

```
uvicorn src.main:app --reload --port 8000
```

Abre `http://127.0.0.1:8000/docs`.

### Interfaz web (SPA) *(Hito 4)*

La misma API sirve la interfaz, así que no hay que levantar nada más:

- SPA: `http://127.0.0.1:8000/`
- Archivos: [`frontend/index.html`](frontend/index.html), [`frontend/styles.css`](frontend/styles.css) y [`frontend/app.js`](frontend/app.js) — HTML, CSS y JavaScript vanilla con `fetch` (sin React/Vue/Angular ni build tools).
- La página ofrece login/registro, lista de tableros con búsqueda, creación de tablero, lista de tareas, creación y eliminación con confirmación, y mensajes visibles para los errores **401, 403, 409 y 422**.
- El JWT se guarda en `sessionStorage` (se borra al cerrar la pestaña), nunca en `localStorage`.

### Contenedor Docker *(Hito 4)*

```
docker build -t proyecto .
docker run --rm -p 8000:8000 --env-file .env proyecto
```

- Imagen base fija `python:3.12-slim`; las dependencias se instalan **antes** de copiar el código.
- El contenedor corre con el usuario `appuser` (sin privilegios), escucha en `0.0.0.0:8000` y ejecuta `alembic upgrade head` antes de arrancar `uvicorn`.
- `.dockerignore` excluye `.env`, `.venv`, `*.db`, `docs/` y `tests/`: la imagen no lleva secretos ni datos locales.
- El puerto se puede cambiar con `PORT` (por ejemplo `-e PORT=8080 -p 8080:8000`).
- Verificación: `tests/test_hito4.py::test_04_dockerfile_cumple_las_reglas` comprueba estas reglas; el build en sí se ejecuta en una máquina con Docker (Codespaces o local).

### Datos de ejemplo *(Hito 3)*

```
python scripts/seed.py
```

Crea el usuario `admin` (contraseña: `admin123`, solo desarrollo) y 5 tableros de ejemplo.

### Pruebas

```
pytest -q
```

Son **38 pruebas**: 8 del contrato inicial (Hito 1), 10 de autenticación y autorización (Hito 2), 13 de persistencia y OWASP (Hito 3) y 7 del Hito 4 (SPA, Dockerfile y flujo E2E). Las pruebas crean una base SQLite temporal aplicando la migración de Alembic.

El flujo E2E completo (registro → login → crear tablero → crear tarea → listar → eliminar → 401 → 403) está en `tests/test_hito4.py::test_06_flujo_e2e_completo`.

## 5. Endpoints

| Método | Ruta | Qué hace | Auth |
| --- | --- | --- | --- |
| POST | `/api/registro` | Crea un usuario | No *(Hito 2)* |
| POST | `/api/token` | Login y JWT | No *(Hito 2)* |
| GET | `/api/tableros` | Lista los míos; admin ve todos | Sí |
| POST | `/api/tableros` | Crea un tablero | Sí |
| GET | `/api/tableros/buscar?texto=` | Busca tableros por nombre (parametrizado) | Sí |
| GET | `/api/tableros/{id}/tareas` | Lista las tareas (`?estado=`) | Sí |
| POST | `/api/tableros/{id}/tareas` | Crea una tarea | Sí |
| GET | `/api/tareas/{id}` | Consulta una tarea | Sí |
| DELETE | `/api/tareas/{id}` | Elimina (dueño o admin) | Sí |
| GET | `/health` | Estado del servicio | No |

> Son **10 endpoints** (el máximo del curso). En el Hito 1 se usa un usuario fijo; desde el Hito 2, la columna **Auth** indica token real.
> El registro (`POST /api/registro`) crea el usuario y su tablero **"Bienvenida"** en una sola transacción (todo-o-nada).
> Además, el Hito 4 sirve la interfaz: `GET /` devuelve la SPA y `/static/*` sus archivos (no es parte de la API).

## 6. Demo

- **URL local:** `http://127.0.0.1:8000` (SPA) y `http://127.0.0.1:8000/docs` (OpenAPI)
- **URL pública (opcional):** [enlace]
- **Video de respaldo (opcional):** [enlace]

**Reproducir la demo desde cero:**

```
Copy-Item .env.example .env      # y cambia SECRET_KEY
pip install -r requirements.txt
alembic upgrade head
python scripts/seed.py           # opcional: admin/admin123 y demo/demo1234
uvicorn src.main:app --port 8000
```

O con Docker (misma versión, en cualquier máquina con el daemon):

```
docker build -t proyecto .
docker run --rm -p 8000:8000 --env-file .env proyecto
```

**Guion de 5 minutos:** salud y docs → registro/login en la SPA → crear tablero y listar → crear tarea y eliminarla → provocar un 401 (botón *Simular 401*) y un 403 (botón *Simular 403*) y explicar la diferencia → pruebas E2E, tag `v1.0-final` y cierre.

**Flujo E2E verificado** (`tests/test_hito4.py::test_06_flujo_e2e_completo` y en vivo con la SPA):

| # | Paso | Resultado |
| :---: | :--- | :--- |
| 1 | Registro | 201 y usuario creado |
| 2 | Login | 200 y token |
| 3 | Crear tablero | 201 |
| 4 | Crear tarea y listar | 201 y 200 con la tarea |
| 5 | Eliminar tarea | 204 y lista sin ella (sin recargar) |
| 6 | Acceso sin token | 401 y regreso al login |
| 7 | Acceso a recurso ajeno | 403 con mensaje claro |

## 7. Hitos y etiquetas

| Hito | Fecha | Tag | Estado |
| --- | --- | --- | --- |
| 1. Contrato y mock | Sesión 10 | `v0.1-hito1` | [x] |
| 2. Capas y seguridad | Sesión 20 | `v0.2-hito2` | [x] |
| 3. Persistencia y OWASP | Sesión 30 | `v0.3-hito3` | [x] |
| 4. Producto | Sesión 40 | `v1.0-final` | [x] |

## 8. Decisiones y evidencias

- Decisiones por hito: [`docs/decisiones.md`](docs/decisiones.md)
- Propuesta: [`docs/00-propuesta.md`](docs/00-propuesta.md)
- Checkpoints: [`docs/checkpoint-01.md`](docs/checkpoint-01.md), [`checkpoint-02.md`](docs/checkpoint-02.md), [`checkpoint-03.md`](docs/checkpoint-03.md)
- Evidencias: [`docs/evidencias/`](docs/evidencias) — `pytest-hito1/2/3/4.txt` (38 pruebas en verde), `demo-viva-hito3.txt` (17/17 verificaciones en vivo) y `demo-viva-hito4.txt` (recorrido completo de la SPA: registro, login, crear, buscar, eliminar y errores 401/403/409/422)

## 9. Equipo

| Integrante | Rol principal | Commits | Contacto |
| --- | --- | --- | --- |
| Amanda Serrato | Backend y datos | [ ] | [ ] |
| [Nombre 2] | Frontend y calidad | [ ] | [ ] |

Acuerdo de equipo: [`docs/equipo.md`](docs/equipo.md).

## 10. IA y autoría

- El código fue comprendido y probado por ambos.
- Las consultas a IA están documentadas en `docs/decisiones.md` (sección *Uso de IA*).
- No se copió código de otro equipo ni del docente sin citar.
- No hay secretos ni datos personales en el repositorio.

## 11. Checklist de entrega

- [x] `pytest` en verde (38 pruebas).
- [x] `/docs` y `/health` responden.
- [x] SPA responde en `/` y sus estáticos en `/static/*`.
- [x] Flujo E2E documentado y en verde (registro → login → tablero → tarea → eliminar → 401 → 403).
- [x] `Dockerfile` y `.dockerignore` (sin `.env`, sin root); sus reglas están verificadas en `tests/test_hito4.py` (el build en sí requiere una máquina con Docker).
- [x] `.env.example` completo y `.env` fuera del repositorio.
- [x] README actualizado (instalación, variables, migración, pruebas y demo).
- [x] Tag `v1.0-final` creado.
- [x] `docs/decisiones.md` con la página del hito.
- [ ] Demo de 5 minutos ensayada.
- [ ] Video de respaldo grabado (opcional).
