# Checkpoint 3 Â· Hito 3

**Equipo:** Amanda Ideth Serrato Carmano, Orlando Tec Ciau y Eunice Esmeralda Uitzil Tuz

**Dominio:** Tablero â†’ Tarea

**Fecha de preparaciÃ³n:** 03/12/2026
**Repositorio:** <https://github.com/Amanda1Serrato/tecnm-desarrollo-web>

## Hecho

- SQLite con SQLAlchemy y migraciÃ³n Alembic `0001_initial` reversible.
- Seed idempotente: administrador configurado por variable de entorno y cinco tableros ficticios con cinco tareas.
- Crear/eliminar tarea y ajustar `total_tareas` quedan dentro de la misma transacciÃ³n.
- BÃºsqueda parametrizada, validaciÃ³n estricta y CORS con orÃ­genes configurables.
- Doce pruebas Hito 3 en `tests/test_hito3.py`, ademÃ¡s de los casos de Hitos 1 y 2.
- Resultado actual: 30/30 pruebas pasan; `alembic check` no detecta diferencias y el ciclo upgrade/downgrade/re-upgrade funciona en una base temporal.
- El seed se ejecutÃ³ dos veces y dejÃ³ 1 admin, 5 tableros y 5 tareas.
- Tag `v0.3-hito3` publicado; identifica el snapshot acumulativo reconstruido para este hito.

## Siguiente

Completar Hito 4: SPA, Dockerfile y flujo E2E. Preparar la demo y la revisiÃ³n del equipo.

## Bloqueo

Confirmar autorizaciÃ³n del equipo de tres personas y completar firmas/acuerdos. Para demo local, definir `SECRET_KEY` y contraseÃ±a del seed en `.env`.

## Demo de 3 minutos

1. Aplicar `alembic upgrade head`, ejecutar seed y abrir `/docs`.
2. Crear un tablero/tarea y reiniciar el proceso para mostrar persistencia.
3. Probar bÃºsqueda normal y payload `' OR '1'='1`.
4. Mostrar rollback simulado y preflight CORS permitido/rechazado.
5. Mostrar salida de `pytest -q`.

