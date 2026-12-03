# Checkpoint 1 · Hito 1

**Equipo:** Amanda Ideth Serrato Carmano, Orlando Tec Ciau y Eunice Esmeralda Uitzil Tuz

**Dominio:** Tablero → Tarea

**Fecha de preparación:** 03/12/2026
**Repositorio:** <https://github.com/Amanda1Serrato/tecnm-desarrollo-web>

## Hecho

- Contrato OpenAPI para tableros y tareas, con ocho pruebas HTTP del Hito 1 en `tests/test_hito1.py`.
- Validación de nombres, títulos, estado y prioridad; errores 422, 404 y 405 con un sobre uniforme.
- La API final ya usa persistencia SQL para que las pruebas cubran también la entrega acumulativa del Hito 3.
- Suite acumulada: 30/30 pruebas en verde; los ocho casos del Hito 1 están en `tests/test_hito1.py`.
- Tag `v0.1-hito1` publicado; comparte el commit acumulado `4b229b9` con los hitos 2 y 3.

## Siguiente

La etapa de capas, registro, JWT y permisos del Hito 2 está implementada. El equipo revisa este contrato y la evidencia antes de cerrar el checkpoint.

## Bloqueo

Confirmar con el docente autorización para equipo de tres personas antes de entregar.

## Demo de 3 minutos

1. Abrir `/docs` y mostrar los modelos `Tablero` y `Tarea`.
2. Registrar una cuenta y obtener un token.
3. Crear un tablero y una tarea.
4. Listar y eliminar la tarea.
5. Enviar un nombre vacío para mostrar 422 y el sobre JSON.

## Evidencia y preguntas

Resultado registrado en `docs/evidencias/README.md`. El equipo completa fecha real de sesión, autoría individual y revisión con el docente.
