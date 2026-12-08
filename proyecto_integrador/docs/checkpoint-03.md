# Checkpoint del Proyecto Integrador

**Equipo:** Amanda Serrato y [Nombre 2]  
**Dominio:** Tablero → Tarea  
**Checkpoint:** 03  
**Hito en curso:** 3 (cerrado) → ensayo del Hito 4  
**Fecha:** 03/12/2026  
**Repositorio:** https://github.com/Amanda1Serrato/tecnm-desarrollo-web

> Copia este archivo a `docs/checkpoint-0X.md`. Extensión máxima: 1 página.  
> Entrega **antes de la clase** y prepárate para una demo de 3 minutos.

---

## 1. Hecho (con evidencia)

¿Qué funciona hoy? Sé concreto: rutas, flujos y pruebas que ya pasan.

- [x] SQLite + SQLAlchemy 2.x con relación 1:N leída desde la base — evidencia: `src/models/orm.py`, `src/db/session.py`
- [x] Migración Alembic reversible (`upgrade head` / `downgrade base` probados) — evidencia: `migrations/versions/0001_crear_esquema.py`
- [x] Operación compuesta transaccional con rollback (usuario + tablero "Bienvenida") — evidencia: `tests/test_hito3.py` caso 11
- [x] Búsqueda parametrizada resistente a SQL Injection — evidencia: casos 09 y 10
- [x] CORS con lista blanca (permitido vs. rechazado) — evidencia: caso 12
- [x] 31 pruebas en verde + 17/17 verificaciones en vivo — evidencia: `docs/evidencias/pytest-hito3.txt`, `demo-viva-hito3.txt`

**Tag o commit actual:** `v0.3-hito3`  
**Pruebas en verde:** `31/31`  
**OpenAPI:** `http://127.0.0.1:8000/docs`

## 2. Siguiente

¿Qué falta para cerrar el hito? Ordena por prioridad.

1. [ ] SPA de una página: login, lista, formulario y eliminar (HTML + CSS + JS vanilla)
2. [ ] Dockerfile y `.env.example` listos para desplegar
3. [ ] Flujo E2E (registro → login → crear → listar → eliminar) y video/demo de 5 minutos
4. [ ] Ensayar la demo con el guion de 5 minutos

**Fecha estimada de cierre:** sesión 40

## 3. Bloqueo

¿Qué no puedes resolver solo? ¿Qué necesitas del docente o de tu compañero?

- Confirmar el nombre completo del segundo integrante (docs con `[Nombre 2]` pendiente).
- Sin otros bloqueos técnicos.

## 4. Demo de 3 minutos

¿Qué mostrarías si te tocara hoy? Escribe el guion breve:

1. `alembic upgrade head` y `python scripts/seed.py` → base con admin + 5 tableros
2. Abrir `/docs`, hacer login y listar tableros (datos que sobreviven al reinicio)
3. Búsqueda normal y payload `' OR '1'='1` → lista vacía
4. Mostrar el rollback del registro forzando un error (o explicar la prueba 11)
5. Preflight CORS con origen permitido y rechazado
6. `pytest -q` → 31 pruebas en verde

## 5. Evidencia de pruebas

```text
tests/test_hito1.py   8 passed
tests/test_hito2.py  10 passed
tests/test_hito3.py  13 passed
======================= 31 passed =======================
```

Salida completa: `docs/evidencias/pytest-hito3.txt` · En vivo: `docs/evidencias/demo-viva-hito3.txt` (17/17)

## 6. Preguntas para el docente

- ¿La SPA debe consumir la API desplegada o basta con `http://127.0.0.1:8000` para la demo?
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
| Riesgo de cierre | [ ] Bajo [x] Medio [ ] Alto |
| Acción acordada | Repartir la SPA (Hito 4) desde ya para no concentrarla en la última semana |
