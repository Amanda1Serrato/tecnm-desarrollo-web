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

**Fecha:** [DD/MM/AAAA]  
**Tag:** `v0.2-hito2`

- **Qué construí:** [resumen]
- **Decisión de diseño:** [por ejemplo, inyectar el repositorio con Depends]
- **Alternativa descartada:** [ ]
- **Trade-off aceptado:** [ ]
- **Qué falta para el Hito 3:** [ ]

---

## Hito 3 · Persistencia y OWASP

**Fecha:** [DD/MM/AAAA]  
**Tag:** `v0.3-hito3`

- **Qué construí:** [resumen]
- **Decisión de diseño:** [esquema, transacción, migración]
- **Alternativa descartada:** [ ]
- **Trade-off aceptado:** [ ]
- **Qué falta para el Hito 4:** [ ]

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
| 2 | [ ] | [ ] | [ ] |
| 3 | [ ] | [ ] | [ ] |
| 4 | [ ] | [ ] | [ ] |
