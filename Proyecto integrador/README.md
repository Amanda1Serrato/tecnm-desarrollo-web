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
- Interfaz: una SPA con login, lista, formulario y eliminar *(Hito 4)*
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
```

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

### Datos de ejemplo *(Hito 3)*

```
python scripts/seed.py
```

Crea el usuario `admin` (contraseña: `admin123`, solo desarrollo) y 5 tableros de ejemplo.

### Pruebas

```
pytest -q
```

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

## 6. Demo

- **URL local:** `http://127.0.0.1:8000`
- **URL pública (opcional):** [enlace]
- **Video de respaldo (opcional):** [enlace]
- **Guion de 5 minutos:** salud → login → crear → listar → eliminar → error controlado → cierre.

## 7. Hitos y etiquetas

| Hito | Fecha | Tag | Estado |
| --- | --- | --- | --- |
| 1. Contrato y mock | Sesión 10 | `v0.1-hito1` | [x] |
| 2. Capas y seguridad | Sesión 20 | `v0.2-hito2` | [x] |
| 3. Persistencia y OWASP | Sesión 30 | `v0.3-hito3` | [x] |
| 4. Producto | Sesión 40 | `v1.0-final` | [ ] |

## 8. Decisiones y evidencias

- Decisiones por hito: [`docs/decisiones.md`](docs/decisiones.md)
- Propuesta: [`docs/00-propuesta.md`](docs/00-propuesta.md)
- Checkpoints: [`docs/checkpoint-01.md`](docs/checkpoint-01.md), [`checkpoint-02.md`](docs/checkpoint-02.md), [`checkpoint-03.md`](docs/checkpoint-03.md)
- Evidencias: [`docs/evidencias/`](docs/evidencias) — `pytest-hito1/2/3.txt` (31 pruebas en verde) y `demo-viva-hito3.txt` (17/17 verificaciones en vivo)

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

- [x] `pytest` en verde.
- [x] `/docs` y `/health` responden.
- [x] README actualizado.
- [x] Tag del hito creado y empujado.
- [x] `docs/decisiones.md` con la página del hito.
- [ ] Demo de 5 minutos ensayada.
