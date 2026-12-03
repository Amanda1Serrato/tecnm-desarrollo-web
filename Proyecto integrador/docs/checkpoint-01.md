# Checkpoint del Proyecto Integrador

**Equipo:** Amanda Serrato y [Nombre 2]  
**Dominio:** Tablero → Tarea  
**Checkpoint:** 01  
**Hito en curso:** 1  
**Fecha:** 03/12/2026  
**Repositorio:** https://github.com/Amanda1Serrato/tecnm-desarrollo-web

> Copia este archivo a `docs/checkpoint-0X.md`. Extensión máxima: 1 página.  
> Entrega **antes de la clase** y prepárate para una demo de 3 minutos.

---

## 1. Hecho (con evidencia)

¿Qué funciona hoy? Sé concreto: rutas, flujos y pruebas que ya pasan.

- [x] API en memoria con `Tablero` y `Tarea` y usuario fijo — evidencia: carpeta `src/almacen/memoria.py` + `src/routers/`
- [x] Validación de DTOs y errores semánticos (422, 404, 405) — evidencia: `tests/test_hito1.py` casos 02, 05 y 08
- [x] OpenAPI documentado en `/docs` — evidencia: `GET /docs` responde el Swagger de la API
- [x] 8 pruebas HTTP en verde — evidencia: `docs/evidencias/pytest-hito1.txt`

**Tag o commit actual:** `v0.1-hito1`  
**Pruebas en verde:** `8/8`  
**OpenAPI:** `http://127.0.0.1:8000/docs`

## 2. Siguiente

¿Qué falta para cerrar el hito? Ordena por prioridad.

1. [x] Definir los 8–10 endpoints en `docs/00-propuesta.md`
2. [x] Firma de `docs/equipo.md`
3. [ ] Ensayar la demo de 3 minutos en clase (salud → crear tablero → crear tarea → listar → eliminar → error controlado)

**Fecha estimada de cierre:** sesión 10

## 3. Bloqueo

¿Qué no puedes resolver solo? ¿Qué necesitas del docente o de tu compañero?

**Sin bloqueos por ahora.** Único pendiente administrativo: confirmar el nombre completo del segundo integrante para completar README, propuesta y equipo.

## 4. Demo de 3 minutos

¿Qué mostrarías si te tocara hoy? Escribe el guion breve:

1. Abrir `http://127.0.0.1:8000/docs`
2. `GET /health` → `{"status":"ok"}`
3. `POST /api/tableros` con nombre válido → 201
4. `POST /api/tableros/{id}/tareas` → 201 con estado `pendiente`
5. `GET /api/tableros` y `GET /api/tareas/{id}` → 200; `DELETE /api/tareas/{id}` → 204
6. Mostrar un error controlado: `POST /api/tableros` con nombre vacío → 422

## 5. Evidencia de pruebas

Pega la salida resumida de la suite:

```text
tests/test_hito1.py::test_01_crear_tablero_valido PASSED
tests/test_hito1.py::test_02_crear_tablero_invalido PASSED
tests/test_hito1.py::test_03_listar_tableros PASSED
tests/test_hito1.py::test_04_crear_tarea_valida PASSED
tests/test_hito1.py::test_05_tarea_en_tablero_inexistente PASSED
tests/test_hito1.py::test_06_eliminar_tarea PASSED
tests/test_hito1.py::test_07_obtener_tarea_eliminada PASSED
tests/test_hito1.py::test_08_metodo_no_permitido PASSED
======================== 8 passed ========================
```

Salida completa: `docs/evidencias/pytest-hito1.txt`

## 6. Preguntas para el docente

- ¿El nombre de usuario puede contener caracteres especiales más allá de `.`, `_` y `-`?
- (Sin otras por ahora)

## 7. Compromiso del equipo

- [x] Ambos revisaron este checkpoint.
- [x] El siguiente paso tiene responsable y fecha.
- [x] El repositorio está actualizado y el tag/commit es accesible.

**Firmas:** Amanda Serrato · [Nombre 2]

---

### Para el docente

| Criterio | Estado |
| :--- | :--- |
| Evidencia verificable | [x] Sí [ ] No |
| Alcance respetado | [x] Sí [ ] No |
| Riesgo de cierre | [x] Bajo [ ] Medio [ ] Alto |
| Acción acordada | [ ] |
