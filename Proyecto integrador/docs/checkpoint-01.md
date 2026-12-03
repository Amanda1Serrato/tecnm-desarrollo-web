# Checkpoint 1 Â· Hito 1

**Equipo:** Amanda Ideth Serrato Carmano, Orlando Tec Ciau y Eunice Esmeralda Uitzil Tuz

**Dominio:** Tablero â†’ Tarea

**Fecha de preparaciÃ³n:** 03/12/2026
**Repositorio:** <https://github.com/Amanda1Serrato/tecnm-desarrollo-web>

## Hecho

- Contrato OpenAPI para tableros y tareas, con ocho pruebas HTTP del Hito 1 en `tests/test_hito1.py`.
- ValidaciÃ³n de nombres, tÃ­tulos, estado y prioridad; errores 422, 404 y 405 con un sobre uniforme.
- La API final ya usa persistencia SQL para que las pruebas cubran tambiÃ©n la entrega acumulativa del Hito 3.
- Suite acumulada: 30/30 pruebas en verde; los ocho casos del Hito 1 estÃ¡n en `tests/test_hito1.py`.
- Tag `v0.1-hito1` publicado; identifica el snapshot acumulativo reconstruido para este hito.

## Siguiente

La etapa de capas, registro, JWT y permisos del Hito 2 estÃ¡ implementada. El equipo revisa este contrato y la evidencia antes de cerrar el checkpoint.

## Bloqueo

Confirmar con el docente autorizaciÃ³n para equipo de tres personas antes de entregar.

## Demo de 3 minutos

1. Abrir `/docs` y mostrar los modelos `Tablero` y `Tarea`.
2. Registrar una cuenta y obtener un token.
3. Crear un tablero y una tarea.
4. Listar y eliminar la tarea.
5. Enviar un nombre vacÃ­o para mostrar 422 y el sobre JSON.

## Evidencia y preguntas

Resultado registrado en `docs/evidencias/README.md`. El equipo completa fecha real de sesiÃ³n, autorÃ­a individual y revisiÃ³n con el docente.

