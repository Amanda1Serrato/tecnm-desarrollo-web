# Pantera: Tableros y Tareas

API REST para que estudiantes organicen proyectos y dividan su trabajo en tareas. Cada tablero pertenece a una cuenta; solo su dueña o un administrador puede consultarlo. El sistema valida las entradas, protege las contraseñas, conserva los cambios en SQLite y permite buscar tableros sin ejecutar como SQL el texto recibido.

**Curso:** Desarrollo de Aplicaciones Web (DAB-2201) · Tecnológico Nacional de México, Campus Cancún

**Equipo:** Amanda Ideth Serrato Carmano, Orlando Tec Ciau y Eunice Esmeralda Uitzil Tuz

**Dominio:** Tablero → Tarea

**Repositorio:** [tecnm-desarrollo-web](https://github.com/Amanda1Serrato/tecnm-desarrollo-web)
**Stack:** Python 3.12+, FastAPI, Pydantic v2, SQLAlchemy, Alembic, SQLite, pytest y HTML/CSS/JavaScript vanilla.

> El dominio Tablero → Tarea se eligió del catálogo de la guía porque permite demostrar la relación 1:N, permisos por dueño, filtros y persistencia sin depender de servicios externos. La guía permite equipos de tres cuando el docente lo autoriza; confirmen ese punto antes de entregar.

## Alcance de los hitos

- **Hito 1:** contrato REST, dos entidades, validación y sobre uniforme de errores. Se conserva `RepositorioEnMemoria` como implementación del prototipo inicial.
- **Hito 2:** capas separadas, dependencia `get_repositorio`, registro, hash bcrypt, JWT, roles `user`/`admin` y autorización por propietario.
- **Hito 3:** persistencia SQLite, migración Alembic reversible, búsqueda parametrizada, CORS de lista blanca y creación de tareas transaccional con contador del tablero.

El proyecto queda en el estado acumulado del Hito 3. La SPA, el Dockerfile y el flujo E2E corresponden al Hito 4.

## Requisitos

- Python 3.12 o posterior (la guía requiere Python 3.10+).
- Git.
- Windows PowerShell, macOS o Linux.

No se necesita instalar un servidor de base de datos: SQLite viene con Python. El frontend del Hito 4 todavía no forma parte de este alcance.

## Preparación en Windows PowerShell

Desde esta carpeta (`Proyecto integrador`):

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edita `.env` y reemplaza `SECRET_KEY` por un valor aleatorio privado. Puedes generarlo con:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Pega el resultado en `SECRET_KEY`. `.env` y `proyecto.db` están excluidos de Git.

## Crear la base de datos y datos de demostración

En `.env`, define una clave solo para el administrador de demostración:

```dotenv
SEED_ADMIN_USERNAME=admin
SEED_ADMIN_PASSWORD=elige-una-clave-larga-y-unica
```

Ejecuta:

```powershell
alembic upgrade head
python -m scripts.seed
```

El seed es idempotente. Crea el usuario `admin` con la contraseña indicada y cinco tableros ficticios, cada uno con una tarea. No hay credenciales predeterminadas.

Para revertir el esquema por completo, después de respaldar cualquier información que quieras conservar:

```powershell
alembic downgrade base
```

## Ejecutar la API

```powershell
uvicorn src.main:app --reload --port 8000
```

- Swagger/OpenAPI: <http://127.0.0.1:8000/docs>
- Especificación JSON: <http://127.0.0.1:8000/openapi.json>
- Salud: <http://127.0.0.1:8000/health>

La base predeterminada es `sqlite:///./proyecto.db`, relativa a esta carpeta. Define `DATABASE_URL` en `.env` para usar otra ubicación o PostgreSQL.

## Pruebas

```powershell
pytest -q
```

La suite incluye ocho casos del contrato inicial, diez de autenticación y autorización, y doce de persistencia y OWASP. Las pruebas crean una base SQLite temporal aplicando la migración Alembic.

## API

Todas las respuestas de error usan `{"error":{"codigo":"...","mensaje":"..."}}`; los errores 422 también incluyen `detalles`. Salvo registro, login y salud, se requiere `Authorization: Bearer <token>`.

| Método | Ruta | Función | Acceso |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/registro` | Registrar una cuenta `user` | Público |
| `POST` | `/api/token` | Validar credenciales y emitir JWT | Público |
| `GET` | `/api/tableros` | Listar los propios; admin ve todos | Autenticado |
| `POST` | `/api/tableros` | Crear un tablero | Autenticado |
| `GET` | `/api/tableros/buscar?texto=...` | Buscar por nombre | Autenticado |
| `GET` | `/api/tableros/{id}/tareas` | Listar tareas del tablero | Dueño o admin |
| `POST` | `/api/tableros/{id}/tareas` | Crear una tarea y actualizar contador | Dueño o admin |
| `GET` | `/api/tareas/{id}` | Consultar una tarea | Dueño o admin |
| `DELETE` | `/api/tareas/{id}` | Eliminar una tarea y bajar contador | Dueño o admin |
| `GET` | `/health` | Estado del servicio | Público |

### Ejemplo de uso

Registra una cuenta:

```powershell
$registro = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/registro `
  -ContentType 'application/json' `
  -Body '{"usuario":"amanda","password":"mi-clave-larga-segura"}'
```

Inicia sesión y crea un tablero:

```powershell
$login = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/token `
  -ContentType 'application/json' `
  -Body '{"usuario":"amanda","password":"mi-clave-larga-segura"}'
$headers = @{ Authorization = "Bearer $($login.access_token)" }
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/tableros `
  -Headers $headers -ContentType 'application/json' -Body '{"nombre":"Proyecto web"}'
```

Los usuarios se registran con rol `user`. El rol `admin` solo se asigna mediante la configuración del seed.

## Estructura

```text
src/
  core/          configuración, JWT, sesión y dependencias
  models/        entidades SQLAlchemy
  repositories/  repositorio SQL y repositorio inicial en memoria
  routers/       rutas FastAPI
  schemas/       contratos Pydantic
  services/      reglas de negocio y permisos
migrations/      migraciones Alembic
scripts/seed.py  administrador y cinco ejemplos ficticios
tests/           30 pruebas organizadas por hito
docs/            propuesta, acuerdo, decisiones y checkpoints
```

## Decisiones y estado de entrega

- Dominio elegido: Tablero → Tarea.
- Diseño y trade-offs: [`docs/decisiones.md`](docs/decisiones.md).
- Propuesta: [`docs/00-propuesta.md`](docs/00-propuesta.md).
- Equipo: [`docs/equipo.md`](docs/equipo.md).
- Evidencia de ejecución: [`docs/evidencias/README.md`](docs/evidencias/README.md).
- El commit `4b229b9` está publicado en `main` y tiene los tags [`v0.1-hito1`](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/tree/v0.1-hito1/Proyecto%20integrador), [`v0.2-hito2`](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/tree/v0.2-hito2/Proyecto%20integrador) y [`v0.3-hito3`](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/tree/v0.3-hito3/Proyecto%20integrador). Los tres apuntan al mismo commit acumulado; no hay snapshots históricos separados por hito. La guía permite equipos de tres solo con autorización docente; completen esa confirmación y las firmas del acuerdo antes de la entrega formal.

## Hitos

| Hito | Resultado implementado | Tag |
| :--- | :--- | :--- |
| 1. Contrato y mock | API, validación, errores y pruebas | `v0.1-hito1` (commit acumulado) |
| 2. Capas y seguridad | JWT, bcrypt, roles y permisos | `v0.2-hito2` (commit acumulado) |
| 3. Persistencia y OWASP | SQLite, Alembic, transacción y controles | `v0.3-hito3` (commit acumulado) |
| 4. Producto | SPA, Docker y flujo E2E | Fuera de este alcance |
