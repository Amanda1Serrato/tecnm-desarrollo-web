# Decisiones del proyecto

**Equipo:** Amanda Serrato y [Nombre 2]  
**Dominio:** Tablero → Tarea

> Una página por hito. No es un diario: es el registro de las decisiones que explican **por qué** el proyecto es como es.

---

## Hito 1 · Contrato y mock

**Fecha:** 03/12/2026  
**Tag:** `v0.1-hito1`

- **Qué construí:** API en memoria con las entidades Tablero y Tarea, siete rutas (salud, tableros y tareas) más las de usuario reservadas al Hito 2, DTOs de entrada/salida con validación de Pydantic, errores de negocio con código semántico (404/405/422) y documentación OpenAPI en `/docs`. Ocho pruebas HTTP en `tests/test_hito1.py`.
- **Decisión de diseño:** separar DTO de entrada (`*Crear`) de DTO de salida (`*Out`): la salida jamás puede filtrar campos internos y la entrada valida antes de tocar el almacén. También se separó el almacén (`src/almacen/memoria.py`) de los routers para que en el Hito 3 solo cambie esa capa.
- **Alternativa descartada:** guardar diccionarios crudos en el router (menos archivos, pero el Hito 2 obliga a capas y habría que reescribir todo).
- **Trade-off aceptado:** en el Hito 1 no hay autenticación real (usuario fijo `demo`) ni base de datos; los datos se pierden al reiniciar el servidor. Es lo que pide la guía para validar el contrato antes de construir las capas.
- **Qué falta para el Hito 2:** separar router → servicio → repositorio con inyección de dependencias, registro con hash de contraseña, login con JWT, roles `user`/`admin`, rutas protegidas con 401/403 y diez pruebas.

---

## Hito 2 · Capas y seguridad

**Fecha:** 03/12/2026  
**Tag:** `v0.2-hito2`

- **Qué construí:** separación en capas `router → servicio → repositorio` con inyección de dependencias (`Depends`), registro de usuarios con contraseña hasheada en **bcrypt**, login que devuelve un **JWT** firmado con expiración, roles `user`/`admin` (RBAC: el admin ve todos los tableros y puede borrar tareas de otros), rutas protegidas con 401 y borrado ajeno con 403. Diez pruebas nuevas en `tests/test_hito2.py` (18 en total).
- **Decisión de diseño:** los repositorios devuelven DTOs (`TableroOut`, `TareaOut`) y un registro interno `UsuarioInterno` que es el único que lleva `password_hash`; así el hash nunca llega a un router ni a una respuesta. El token se valida en `core/deps.py` (`get_usuario_actual`), que es la única puerta de entrada a las rutas protegidas.
- **Alternativa descartada:** usar `OAuth2PasswordRequestForm` (form-urlencoded) en `/api/token`; se descartó porque la SPA del Hito 4 enviará JSON con `fetch` y el contrato quedó en la propuesta como JSON.
- **Trade-off aceptado:** en el Hito 2 los datos siguen en memoria (la persistencia es del Hito 3), así que un reinicio del servidor borra todo. A cambio, el contrato y la seguridad quedaron probados antes de tocar la base de datos.
- **Qué falta para el Hito 3:** SQLAlchemy + SQLite, migración Alembic, transacción con rollback en el registro (usuario + tablero de bienvenida), CORS con lista blanca, script `seed` y las doce pruebas de OWASP.

---

## Hito 3 · Persistencia y OWASP

**Fecha:** 03/12/2026  
**Tag:** `v0.3-hito3`

- **Qué construí:** los datos pasaron de memoria a **SQLite** con **SQLAlchemy 2.x** (modelos ORM con llave primaria, foránea y relación 1:N) y migración **Alembic** (`alembic upgrade head` / `downgrade base`, verificados). Repositorios ahora reciben la sesión por petición (`get_db`), el registro de usuario se volvió una **operación transaccional** (usuario + tablero "Bienvenida", con rollback si algo falla), se agregó `GET /api/tableros/buscar?texto=` con consulta parametrizada, **CORS con lista blanca** (nunca `*`), manejo global de errores 500 sin trazas y `scripts/seed.py` (admin + demo + 5 tableros de ejemplo). Doce pruebas nuevas (31 en total).
- **Decisión de diseño:** *unit of work* por petición: los repositorios solo hacen `flush()` y el **servicio** hace `commit()`/`rollback()`. Así la operación compuesta (usuario + tablero de bienvenida) es atómica y cada endpoint cierra su propia transacción. La sesión se cierra siempre en `get_db` (`try/finally`).
- **Alternativa descartada:** hacer commit dentro de cada repositorio. Se descartó porque rompería la transacción compuesta: si el tablero de bienvenida falla, el usuario quedaría creado a medias.
- **Trade-off aceptado:** las pruebas crean el esquema con `Base.metadata.create_all` sobre SQLite **en memoria** (aislamiento y velocidad); el esquema de producción lo crea y versiona Alembic, que está probado por separado con `upgrade`/`downgrade`. En SQLite no hay bloqueos de concurrencia real: suficiente para desarrollo y demo, no para producción multiusuario.
- **Qué falta para el Hito 4:** SPA de una página (login, lista, formulario, eliminar), Dockerfile, variables de entorno listas para desplegar, flujo E2E y demo de 5 minutos.

---

## Hito 4 · Producto

**Fecha:** 08/12/2026  
**Tag:** `v1.0-final`

- **Qué construí:** una **SPA de una página** en `frontend/` (`index.html`, `styles.css`, `app.js`, HTML/CSS/JS vanilla con `fetch`) que la propia API sirve en `GET /` y en `/static/*`. La interfaz tiene login/registro con pestañas, lista de tableros con búsqueda (`/api/tableros/buscar`), formulario de creación de tablero, lista de tareas del tablero seleccionado, creación de tarea (estado, prioridad y fecha límite) y eliminación con `confirm()`. Todos los errores se muestran de forma visible: **401** (limpia el token y regresa al login), **403**, **409**, **422** (lista campo por campo) y 404/500. Además: `Dockerfile` + `.dockerignore`, `.env.example` con `PORT`, README con instalación/migración/pruebas/demo, 7 pruebas nuevas (`tests/test_hito4.py`, **38 en verde**) con el flujo E2E completo y la verificación estática del Dockerfile.
- **Decisión de diseño:** el token vive en **`sessionStorage`** y toda la comunicación pasa por una sola función `pedir()` que agrega el `Authorization`, serializa JSON y convierte la respuesta de error en un mensaje legible; así el manejo de 401/403/422 está en un solo lugar y no se repite en cada evento. La SPA se sirve desde la misma API (mismo origen), por lo que no necesita CORS y no se agregó ningún origen a la lista blanca. El contenedor ejecuta `alembic upgrade head && uvicorn ... --host 0.0.0.0` para que la base nazca en cada arranque.
- **Alternativa descartada:** montar `StaticFiles` en la raíz (`/`) como única ruta. Se descartó porque un montaje en `/` intercepta también las rutas desconocidas y compite con `/docs` y `/api`; se prefirió una ruta explícita `GET /` más un montaje en `/static`.
- **Trade-off aceptado:** el Dockerfile **no** fue construido en esta máquina porque no hay daemon de Docker (ni WSL/podman) instalado. Sus reglas (versión fija, dependencias antes del código, usuario sin privilegios, sin `.env`, `0.0.0.0:8000`) quedan verificadas por `test_04_dockerfile_cumple_las_reglas` y el build real se ejecuta en Codespaces o en la máquina del docente durante la demo. También se aceptó que en el contenedor la SQLite viva dentro del contenedor: si se reinicia sin volumen se pierden los datos de la demo (aceptable para una demostración de 5 minutos).
- **Qué aprendí al integrar el frontend:** que el contrato del backend se "prueba de verdad" al consumirlo: el 422 de Pydantic llega como **lista** de objetos (`loc`/`msg`) y no como texto, así que la interfaz tuvo que traducirlo; que un `hidden` en HTML se pierde si una clase declara `display` (la rejilla tapaba el panel de la app antes del login, se corregió con `[hidden] { display: none !important }`); y que las peticiones son asíncronas: un `fetch` tarda más que un `evaluate`, así que toda actualización de lista debe esperar la respuesta en lugar de leer el DOM de inmediato.
- **Qué problema de despliegue resolví:** dos. (1) *Base de datos en la imagen*: en vez de copiar `proyecto.db` (prohibido por `.dockerignore` y sin sentido en una imagen), el arranque ejecuta la migración de Alembic, así que `docker build` + `docker run` funcionan en limpio solo con `.env.example`. (2) *Puerto y secretos*: `PORT` se lee en el `CMD` y `.env` queda fuera de la imagen y del repositorio; el único archivo que entra al build es `.env.example`, sin valores reales de producción.
- **Qué haría con una semana más (sin implementarlo):** (1) pruebas E2E de navegador con Playwright que ejerciten la SPA en lugar de solo la API; (2) despliegue en Render/Railway con PostgreSQL y un volumen para la base; (3) refresco automático del token y un interceptor de errores centralizado con toasts accesibles (`role="status"`); (4) paginación y filtro por estado en la lista de tareas; (5) GitHub Actions que ejecute `pytest` y `docker build` en cada push y suba la evidencia.

---

## Uso de IA

| Hito | Consulta | Qué acepté | Qué corregí |
| :--- | :--- | :--- | :--- |
| 1 | Estructura del contrato (DTOs de entrada/salida, códigos de error) y redacción de las 8 pruebas del Hito 1. | Separar `TableroCrear`/`TableroOut`, usar `ErrorNegocio` para 404 y limpiar el almacén entre pruebas. | El filtro `?estado=` se pasó como `Enum` de Pydantic para que un valor fuera de catálogo diera 422 en lugar de ignorarse; los nombres de las pruebas se numeraron para dejar constancia del orden. |
| 2 | Registro/login con JWT, capas router→servicio→repositorio, RBAC y suite de 10 pruebas. | Inyectar repositorios y servicios con `Depends`; `UsuarioInterno` como único portador del hash. | El aviso de PyJWT por clave HMAC corta (<32 bytes): se amplió el `SECRET_KEY` por defecto y el de `.env.example`. El login se dejó en JSON (no form) para que la SPA use `fetch` sin complicaciones. |
| 3 | Estructura de la migración de Alembic (ini/env.py/versión), modelos ORM con SQLAlchemy 2.x (`Mapped`/`mapped_column`) y el patrón de transacción por servicio con `flush()` + `commit()`/`rollback()`. | `get_db` con sesión por petición, migración versionada con `upgrade`/`downgrade` y la operación compuesta del registro (usuario + tablero "Bienvenida"). | Se corrigió el `seed` que pasaba las fechas como texto (SQLite exige objetos `date`) y las pruebas que asumían listas vacías: el registro ahora crea el tablero de bienvenida, así que los tests verifican pertenencia en lugar de contar 0 o 1. La búsqueda se parametrizó con `LIKE` de SQLAlchemy para que `' OR '1'='1` devuelva lista vacía. |
| 4 | Estructura de la SPA vanilla (login, listas, formularios y manejo de errores con `fetch`), reglas del `Dockerfile` reproducible y redacción de las 7 pruebas del Hito 4 (incluido el flujo E2E). | Centralizar las llamadas en `pedir()` con el token en `sessionStorage`, `.dockerignore` con `.env`/`*.db` fuera de la imagen y verificar el Dockerfile con un test estático cuando no hay daemon disponible. | Se corrigió el panel de la app que se veía antes de iniciar sesión: la clase `.rejilla` declaraba `display: grid` y anulaba el atributo `hidden`; se agregó `[hidden] { display: none !important }`. También se afinó la prueba que prohibía la palabra `localStorage` (aparecía en un comentario explicativo): ahora prohíbe `localStorage.setItem`/`getItem`. |
