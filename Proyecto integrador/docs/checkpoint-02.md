# Checkpoint 2 · Hito 2

**Equipo:** Amanda Ideth Serrato Carmano, Orlando Tec Ciau y Eunice Esmeralda Uitzil Tuz

**Dominio:** Tablero → Tarea

**Fecha de preparación:** 03/12/2026
**Repositorio:** <https://github.com/Amanda1Serrato/tecnm-desarrollo-web>

## Hecho

- Separación router → servicio → repositorio y dependencia `get_repositorio` con `Depends`.
- Registro con bcrypt; JWT firmado con sujeto, rol y expiración; rol admin asignado solo por seed.
- Rutas protegidas: 401 para falta/token inválido, 403 para recurso ajeno; admin ve todos los tableros.
- Diez pruebas de auth y autorización en `tests/test_hito2.py`.
- Suite acumulada: 30/30 pruebas en verde; las diez pruebas de este hito están incluidas.
- Tag `v0.2-hito2` publicado; comparte el commit acumulado `4b229b9` con los hitos 1 y 3.

## Siguiente

Persistencia SQLAlchemy, migración Alembic, transacción, búsqueda parametrizada, CORS y sus doce pruebas están implementados para el Hito 3. El equipo revisa su resultado y la evidencia antes del cierre.

## Bloqueo

Confirmar con el docente autorización para equipo de tres personas antes de entregar.

## Demo de 3 minutos

1. Registrar e iniciar sesión.
2. Acceder a `/api/tableros` con el Bearer token.
3. Repetir sin token y con un token alterado para mostrar 401.
4. Probar eliminación de recurso ajeno (403) y lista global como admin.
5. Ejecutar `pytest -q tests/test_hito2.py`.
