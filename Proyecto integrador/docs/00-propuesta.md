# Propuesta del Proyecto Integrador

**Curso:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Equipo:** Amanda Serrato y [Nombre 2]  
**Dominio elegido:** Tablero → Tarea  
**Repositorio:** https://github.com/Amanda1Serrato/tecnm-desarrollo-web  
**Fecha:** 03/12/2026

> Entrega: **sesión 4**, antes de la clase. Extensión máxima: 2 páginas.

---

## 1. Problema y usuario

Las personas con varias asignaturas y compromisos anotan sus pendientes en listas dispersas (notas del teléfono, chats o papel) y no tienen una vista rápida de qué está pendiente, en curso o terminado, ni qué es urgente. **Tablero → Tarea** es una aplicación web donde cada usuario crea sus propios tableros (por curso, por trabajo o de vida personal) y dentro de ellos registra tareas con estado, prioridad y fecha límite. La resuelve para estudiantes y cualquier persona que necesite organizar pendientes sin depender de datos externos ni de integraciones.

## 2. Entidades

### Entidad principal: Tablero

| Campo | Tipo | Obligatorio | Regla |
| :--- | :--- | :---: | :--- |
| id | entero | sí | generado por el servidor |
| nombre | texto | sí | 1–80 caracteres, no puede quedar vacío |
| descripcion | texto | no | máximo 500 caracteres |
| usuario_id | entero | sí | dueño del registro |

### Entidad secundaria: Tarea

| Campo | Tipo | Obligatorio | Regla |
| :--- | :--- | :---: | :--- |
| id | entero | sí | generado por el servidor |
| tablero_id | entero | sí | llave foránea a tableros |
| titulo | texto | sí | 1–120 caracteres, no puede quedar vacío |
| estado | texto | no | `pendiente` \| `en_progreso` \| `hecha` (default `pendiente`) |
| prioridad | texto | no | `baja` \| `media` \| `alta` (default `media`) |
| fecha_limite | fecha | no | formato `AAAA-MM-DD` |

### Usuario

| Campo | Tipo | Regla |
| :--- | :--- | :--- |
| id | entero | generado por el servidor |
| usuario | texto | único, 3–30 caracteres |
| password_hash | texto | nunca se devuelve |
| rol | texto | `user` o `admin` |

**Relación:** Tablero 1 → N Tarea.

## 3. Endpoints

Máximo 10. Marca con `*` los que existen desde el Hito 1.

| # | Método | Ruta | Qué hace | Auth | Hito |
| :---: | :--- | :--- | :--- | :---: | :---: |
| 1 | POST | `/api/registro` | Crea usuario | No | 2 |
| 2 | POST | `/api/token` | Login y JWT | No | 2 |
| 3 | GET | `/api/tableros` | Lista los míos; admin ve todos | Sí | 1* |
| 4 | POST | `/api/tableros` | Crea un tablero | Sí | 1* |
| 5 | GET | `/api/tableros/{id}/tareas` | Lista tareas (`?estado=`) | Sí | 1* |
| 6 | POST | `/api/tableros/{id}/tareas` | Crea una tarea | Sí | 1* |
| 7 | GET | `/api/tareas/{id}` | Consulta una tarea | Sí | 1* |
| 8 | DELETE | `/api/tareas/{id}` | Elimina (dueño o admin) | Sí | 1* |
| 9 | GET | `/health` | Estado del servicio | No | 1* |
| 10 | GET | `/api/tableros/buscar?texto=` | Busca tableros por nombre (SQL parametrizado) | Sí | 3 |

> En el Hito 1 se usa un usuario fijo; la autenticación real llega en el Hito 2.
> **Cambio documentado (Hito 3):** el punto 10 era `GET /api/tableros/{id}/resumen`; se sustituyó por el endpoint de **búsqueda** porque la guía del Hito 3 exige demostrar consultas parametrizadas contra SQL Injection y el máximo del curso es de 10 endpoints. Se mantiene en 10.

## 4. Reglas de negocio

1. `estado` solo puede ser `pendiente`, `en_progreso` o `hecha`; `prioridad` solo `baja`, `media` o `alta`. Un valor fuera del catálogo responde **422**.
2. Solo el dueño ve sus tableros y tareas; un usuario con rol `admin` ve los de todos.
3. Solo el dueño o un `admin` pueden eliminar una tarea; cualquier otro usuario recibe **403**.
4. Filtro por estado: `GET /api/tableros/{id}/tareas?estado=pendiente`.
5. Búsqueda (`/buscar`, Hito 3): `GET /api/tableros/buscar?texto=...` devuelve los tableros cuyo nombre contiene el texto, con consulta SQL **parametrizada** (un payload como `' OR '1'='1` devuelve 200 con lista vacía, nunca toda la tabla). Un usuario solo busca entre sus tableros; un `admin` busca en todos.

## 5. Casos de prueba del Hito 1

| # | Caso | Entrada | Resultado esperado |
| :---: | :--- | :--- | :--- |
| 1 | Crear tablero válido | `{"nombre": "Proyecto integrador"}` | 201 |
| 2 | Crear tablero inválido | `{"nombre": "   "}` | 422 |
| 3 | Listar tableros | — | 200 y lista con lo creado |
| 4 | Crear tarea válida | `{"titulo": "Comprar material"}` | 201 con estado `pendiente` |
| 5 | Tarea en tablero inexistente | `tablero_id = 999` | 404 |
| 6 | Eliminar tarea | id de una tarea creada | 204 sin cuerpo |
| 7 | Obtener tarea eliminada | mismo id | 404 |
| 8 | Método no permitido | `DELETE /api/tableros` | 405 |

## 6. Riesgos y mitigación

| Riesgo | Probabilidad | Impacto | Mitigación |
| :--- | :---: | :---: | :--- |
| Trabajar todo en el último día | alta | alto | Un commit y un tag por hito; checkpoints en las sesiones 15, 25 y 35. |
| Conflictos de integración en Git | media | medio | `main` siempre ejecutable; nada se integra sin que el otro lo pruebe. |
| Alcance que crece sin autorización | media | alto | Regla de oro de la guía: sin aprobación escrita no entra nada nuevo. |

## 7. Plan por hito

| Hito | Qué tendremos listo | Responsable principal |
| :--- | :--- | :--- |
| 1 | Mock API en memoria, OpenAPI, validación y 8 pruebas | Amanda Serrato (backend) |
| 2 | Capas router/servicio/repositorio, registro/login, JWT y RBAC | Amanda Serrato (backend) |
| 3 | SQLite + SQLAlchemy + Alembic, transacciones, CORS y 12 pruebas | [Nombre 2] (calidad) |
| 4 | SPA de una página, Dockerfile, variables de entorno y demo | [Nombre 2] (frontend) |

## 8. Roles y compromiso

| Integrante | Rol principal | Horas estimadas por semana | Commits por hito |
| :--- | :--- | :---: | :---: |
| Amanda Serrato | Backend y datos | 4 | ≥ 1 |
| [Nombre 2] | Frontend y calidad | 4 | ≥ 1 |

- [x] Ambos leyeron la guía oficial.
- [x] Ambos aceptan el alcance y las reglas.
- [x] Ambos se comprometen a tener al menos un commit por hito.

## 9. Declaración de alcance

Confirmamos que el proyecto:

- [x] Usa **2 entidades de negocio + usuario**.
- [x] Tiene **8–10 endpoints**.
- [x] No incluye pagos, chat, tiempo real, IA, apps móviles ni APIs externas.
- [x] Usa el stack permitido.
- [x] No copia el dominio ni el código de los laboratorios.

**Firmas:** Amanda Serrato · [Nombre 2]
