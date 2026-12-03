# Evidencias de ejecución

**Fecha de verificación:** 03/12/2026

**Entorno:** Windows, Python 3.12, SQLite temporal.

## Suite automatizada

Comando ejecutado:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
```

Resultado: **30 passed** (8 pruebas Hito 1, 10 Hito 2 y 12 Hito 3).

## Persistencia y migraciones

En una base SQLite temporal se ejecutó:

```text
alembic upgrade head
alembic check       -> No new upgrade operations detected.
alembic downgrade base
alembic upgrade head
```

El seed se ejecutó dos veces. Resultado final: **1 admin, 5 tableros y 5 tareas**, sin duplicados.

## Herramientas

- `pip check`: `No broken requirements found.`
- `compileall` sobre `src`, `scripts`, `migrations` y `tests`: correcto.

La base usada para pruebas se crea fuera del repositorio. No se guardan contraseñas, claves ni tokens en esta evidencia. Para la entrega, el equipo agrega el commit/tag que publique después de revisar y firmar.
