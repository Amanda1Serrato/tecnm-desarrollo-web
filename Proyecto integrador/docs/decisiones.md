# Decisiones del proyecto

**Equipo:** Amanda Ideth Serrato Carmano, Orlando Tec Ciau y Eunice Esmeralda Uitzil Tuz

**Dominio:** Tablero → Tarea
**Asistencia de IA:** se usó un asistente para implementar y revisar el borrador técnico de estos hitos. El equipo debe leer, ejecutar, comprender y corregir el material antes de firmar o presentarlo.

## Hito 1 · Contrato y mock

**Fecha de preparación:** 03/12/2026 · **Tag:** `v0.1-hito1` (publicado en el commit acumulado `4b229b9`)

- **Qué se construyó:** el contrato acumulado conserva los DTOs Pydantic para tableros y tareas, rutas REST, validación de campos, OpenAPI y errores JSON uniformes. `RepositorioEnMemoria` conserva una implementación volátil de referencia; el servidor final usa SQLAlchemy.
- **Decisión:** representar el dominio Tablero → Tarea con nombres y estados explícitos; validar en el borde HTTP y mantener la relación 1:N.
- **Alternativa descartada:** usar biblioteca/libros; la guía prohíbe emplear el dominio de laboratorios.
- **Trade-off:** una implementación en memoria es sencilla y rápida, pero pierde datos al reiniciar y no gestiona múltiples procesos.
- **Qué siguió para el Hito 2:** separar router, servicio y repositorio; autenticar usuarios y aplicar permisos por propietario.
- **Asistencia de IA:** se generó un borrador de arquitectura, contrato y pruebas; el equipo debe verificar reglas y ejemplos antes de entregar.

## Hito 2 · Capas y seguridad

**Fecha de preparación:** 03/12/2026 · **Tag:** `v0.2-hito2` (publicado en el commit acumulado `4b229b9`)

- **Qué se construyó:** routers HTTP, servicio de dominio, repositorio inyectable con `Depends`, registro, contraseñas bcrypt, JWT firmado con `sub`, `rol` y expiración, roles `user`/`admin` y respuestas 401/403 diferenciadas.
- **Decisión:** validar que el rol dentro del JWT aún coincide con el rol del usuario en la base; una cuenta inexistente o token alterado recibe 401.
- **Alternativa descartada:** guardar contraseñas de texto plano o asignar rol admin desde el endpoint público.
- **Trade-off:** el JWT de desarrollo usa una clave efímera si no se configura `.env`; tras un reinicio esos tokens dejan de servir. En despliegue se exige `SECRET_KEY` explícita.
- **Qué siguió para el Hito 3:** sustituir el almacenamiento de ejecución por SQLAlchemy y añadir migraciones, rollback, búsqueda parametrizada y CORS permitido explícitamente.
- **Asistencia de IA:** se pidió ayuda para proponer capas y casos de prueba; se corrigieron rutas y reglas según la guía local del curso.

## Hito 3 · Persistencia y OWASP

**Fecha de preparación:** 03/12/2026 · **Tag:** `v0.3-hito3` (publicado en el commit acumulado `4b229b9`)

- **Qué se construyó:** modelos SQLAlchemy para usuario, tablero y tarea; SQLite de desarrollo; migración Alembic reversible; seed idempotente con administrador configurable y cinco ejemplos ficticios; contador actualizado en la misma transacción; búsqueda `ilike` con parámetros enlazados; CORS de lista blanca.
- **Decisión:** SQLite evita servicios adicionales en local. El contador del tablero hace visible una operación compuesta: si falla su actualización, el insert de tarea se revierte en la misma sesión.
- **Alternativa descartada:** `create_all` como instalación del esquema; se eligió una revisión versionada para que `upgrade` y `downgrade` sean repetibles.
- **Trade-off:** el seed necesita una contraseña de administrador definida por el operador en `.env`; no se distribuyen credenciales de demostración fijas.
- **Qué falta para el Hito 4:** SPA de login/listado/alta/borrado, Dockerfile y flujo E2E; queda fuera de este encargo.
- **Asistencia de IA:** se solicitó implementación, documentación y revisión. El equipo debe inspeccionar, probar y apropiarse del código antes de declarar autoría final.

## Hito 4 · Producto

Pendiente. No se implementó en este alcance.
