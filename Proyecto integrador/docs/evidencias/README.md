# Evidencias de ejecuciÃ³n

**Fecha de verificaciÃ³n:** 03/12/2026

**Entorno:** Windows, Python 3.12, SQLite temporal.

## Suite automatizada

Comando ejecutado:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
```

Resultado: **30 passed** (8 pruebas Hito 1, 10 Hito 2 y 12 Hito 3).

## Persistencia y migraciones

En una base SQLite temporal se ejecutÃ³:

```text
alembic upgrade head
alembic check       -> No new upgrade operations detected.
alembic downgrade base
alembic upgrade head
```

El seed se ejecutÃ³ dos veces. Resultado final: **1 admin, 5 tableros y 5 tareas**, sin duplicados.

## Herramientas

- `pip check`: `No broken requirements found.`
- `compileall` sobre `src`, `scripts`, `migrations` y `tests`: correcto.

La base usada para pruebas se crea fuera del repositorio. No se guardan contraseÃ±as, claves ni tokens en esta evidencia. Los tags `v0.1-hito1`, `v0.2-hito2` y `v0.3-hito3` estÃ¡n publicados sobre el commit acumulado `4b229b9`; las firmas y la autorizaciÃ³n docente siguen pendientes.


