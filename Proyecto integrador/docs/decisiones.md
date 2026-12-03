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

**Fecha:** [DD/MM/AAAA]  
**Tag:** `v1.0-final`

- **Qué construí:** [resumen]
- **Decisión de diseño:** [SPA, Dockerfile, demo]
- **Alternativa descartada:** [ ]
- **Trade-off aceptado:** [ ]
- **Qué haría con una semana más:** [sin implementarlo]

---

## Uso de IA

| Hito | Consulta | Qué acepté | Qué corregí |
| :--- | :--- | :--- | :--- |
| 1 | Estructura del contrato (DTOs de entrada/salida, códigos de error) y redacción de las 8 pruebas del Hito 1. | Separar `TableroCrear`/`TableroOut`, usar `ErrorNegocio` para 404 y limpiar el almacén entre pruebas. | El filtro `?estado=` se pasó como `Enum` de Pydantic para que un valor fuera de catálogo diera 422 en lugar de ignorarse; los nombres de las pruebas se numeraron para dejar constancia del orden. |
| 2 | Registro/login con JWT, capas router→servicio→repositorio, RBAC y suite de 10 pruebas. | Inyectar repositorios y servicios con `Depends`; `UsuarioInterno` como único portador del hash. | El aviso de PyJWT por clave HMAC corta (<32 bytes): se amplió el `SECRET_KEY` por defecto y el de `.env.example`. El login se dejó en JSON (no form) para que la SPA use `fetch` sin complicaciones. |
| 3 | Estructura de la migración de Alembic (ini/env.py/versión), modelos ORM con SQLAlchemy 2.x (`Mapped`/`mapped_column`) y el patrón de transacción por servicio con `flush()` + `commit()`/`rollback()`. | `get_db` con sesión por petición, migración versionada con `upgrade`/`downgrade` y la operación compuesta del registro (usuario + tablero "Bienvenida"). | Se corrigió el `seed` que pasaba las fechas como texto (SQLite exige objetos `date`) y las pruebas que asumían listas vacías: el registro ahora crea el tablero de bienvenida, así que los tests verifican pertenencia en lugar de contar 0 o 1. La búsqueda se parametrizó con `LIKE` de SQLAlchemy para que `' OR '1'='1` devuelva lista vacía. |
| 4 | [ ] | [ ] | [ ] |
