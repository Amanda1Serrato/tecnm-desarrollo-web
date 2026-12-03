# Checkpoint 2 Â· Hito 2

**Equipo:** Amanda Ideth Serrato Carmano, Orlando Tec Ciau y Eunice Esmeralda Uitzil Tuz

**Dominio:** Tablero â†’ Tarea

**Fecha de preparaciÃ³n:** 03/12/2026
**Repositorio:** <https://github.com/Amanda1Serrato/tecnm-desarrollo-web>

## Hecho

- SeparaciÃ³n router â†’ servicio â†’ repositorio y dependencia `get_repositorio` con `Depends`.
- Registro con bcrypt; JWT firmado con sujeto, rol y expiraciÃ³n; rol admin asignado solo por seed.
- Rutas protegidas: 401 para falta/token invÃ¡lido, 403 para recurso ajeno; admin ve todos los tableros.
- Diez pruebas de auth y autorizaciÃ³n en `tests/test_hito2.py`.
- Suite acumulada: 30/30 pruebas en verde; las diez pruebas de este hito estÃ¡n incluidas.
- Tag `v0.2-hito2` publicado; identifica el snapshot acumulativo reconstruido para este hito.

## Siguiente

Persistencia SQLAlchemy, migraciÃ³n Alembic, transacciÃ³n, bÃºsqueda parametrizada, CORS y sus doce pruebas estÃ¡n implementados para el Hito 3. El equipo revisa su resultado y la evidencia antes del cierre.

## Bloqueo

Confirmar con el docente autorizaciÃ³n para equipo de tres personas antes de entregar.

## Demo de 3 minutos

1. Registrar e iniciar sesiÃ³n.
2. Acceder a `/api/tableros` con el Bearer token.
3. Repetir sin token y con un token alterado para mostrar 401.
4. Probar eliminaciÃ³n de recurso ajeno (403) y lista global como admin.
5. Ejecutar `pytest -q tests/test_hito2.py`.

