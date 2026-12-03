# Checkpoint del Proyecto Integrador

**Equipo:** Amanda Serrato y [Nombre 2]  
**Dominio:** Tablero → Tarea  
**Checkpoint:** 02  
**Hito en curso:** 2 (cerrado) → 3  
**Fecha:** 03/12/2026  
**Repositorio:** https://github.com/Amanda1Serrato/tecnm-desarrollo-web

> Copia este archivo a `docs/checkpoint-0X.md`. Extensión máxima: 1 página.  
> Entrega **antes de la clase** y prepárate para una demo de 3 minutos.

---

## 1. Hecho (con evidencia)

¿Qué funciona hoy? Sé concreto: rutas, flujos y pruebas que ya pasan.

- [x] Capas `router → servicio → repositorio` con inyección de dependencias — evidencia: `src/routers/`, `src/services/`, `src/repositories/`
- [x] Registro con hash bcrypt, login con JWT y roles `user`/`admin` (RBAC) — evidencia: `tests/test_hito2.py` casos 01–05, 09, 10
- [x] Rutas protegidas (401 sin token) y borrado ajeno prohibido (403) — evidencia: casos 06 y 10
- [x] 18 pruebas en verde (8 del Hito 1 + 10 del Hito 2) — evidencia: `docs/evidencias/pytest-hito2.txt`

**Tag o commit actual:** `v0.2-hito2`  
**Pruebas en verde:** `18/18`  
**OpenAPI:** `http://127.0.0.1:8000/docs`

## 2. Siguiente

¿Qué falta para cerrar el hito? Ordena por prioridad.

1. [x] SQLite + SQLAlchemy + migración Alembic
2. [x] Operación transaccional con rollback (usuario + tablero "Bienvenida")
3. [x] CORS con lista blanca y búsqueda parametrizada (SQLi)
4. [ ] Ensayar la demo de 3 minutos del Hito 3 en clase

**Fecha estimada de cierre:** sesión 30

## 3. Bloqueo

¿Qué no puedes resolver solo? ¿Qué necesitas del docente o de tu compañero?

**Sin bloqueos por ahora.** Pendiente administrativo: confirmar el nombre completo del segundo integrante para completar README, propuesta y equipo.

## 4. Demo de 3 minutos

¿Qué mostrarías si te tocara hoy? Escribe el guion breve:

1. `alembic upgrade head` → crea `usuarios`, `tableros`, `tareas`
2. `POST /api/registro` → 201 y aparece el tablero "Bienvenida" (transacción)
3. `POST /api/token` → JWT; `GET /api/tableros` con el token → 200
4. Crear tablero y tarea, reiniciar el servidor, listar → el dato sigue (SQLite)
5. `GET /api/tableros/buscar?texto=' OR '1'='1` → 200 con lista vacía
6. `pytest -q` → 18 (Hito 2) / 31 pruebas (Hito 3) en verde

## 5. Evidencia de pruebas

```text
tests/test_hito1.py  8 passed
tests/test_hito2.py 10 passed
====================== 18 passed ======================
```

Salida completa: `docs/evidencias/pytest-hito2.txt`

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
