# Bitacora de la sesion 01 - Encuadre y diagnostico HTTP

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)
**Docente:** MCC. Ivan Marquez Larios (`ijmarquezl`)
**Estudiante:** Amanda Ideth Serrato Carmano
**Matricula:** 23531056 (dato anotado en la bitacora de la sesion 08; verificar)
**Track:** Python / FastAPI
**Fecha de esta revision de evidencia:** 04/12/2026. La fecha original de la sesion no esta registrada en el cuaderno guardado.

> Esta bitacora se completo contrastando el cuaderno de sesion 01 que esta en el repositorio. No se presenta como una corrida historica de Amanda.

## 1. Resultado y evidencia disponible

El contrato del laboratorio pide:

- `GET /api/estado`: HTTP 200 y `{"servidor":"ok","curso":"DAB-2201"}`.
- `POST /api/eco` con `{"mensaje":"hola"}`: HTTP 200 y eco del mensaje.
- JSON mal formado en `/api/eco`: HTTP 422 sin detener el servidor.
- `GET /api/eco`: HTTP 405.

**Estado comprobable en el repositorio:** el cuaderno `laboratorios/sesion01/sesion01_laboratorio.ipynb` conserva el esqueleto inicial de `app.py`, pero no tiene una ejecucion guardada ni salida de verificacion. Por eso no afirmo que los cuatro casos hayan pasado. Amanda debe ejecutar el cuaderno y pegar aqui la salida real para cerrar esta evidencia.

## 2. Criterios de aceptacion

| Caso | Estado en la evidencia guardada |
| :--- | :--- |
| Servidor vivo y JSON 200 | Sin salida guardada; pendiente de verificar |
| Eco devuelve el mensaje 200 | Sin salida guardada; pendiente de verificar |
| JSON roto responde 422 | Sin salida guardada; pendiente de verificar |
| Metodo incorrecto responde 405 | Sin salida guardada; pendiente de verificar |

## 3. Contrato C-R-E-O

| Elemento | Definicion tecnica |
| :--- | :--- |
| Contexto | Python, FastAPI y el harness `laboratorios/verificar.py` del curso. |
| Rol | Desarrollador backend que implementa y prueba una API HTTP pequena. |
| Especificacion | GET `/api/estado`, POST `/api/eco`, JSON roto con 422 y metodo no permitido con 405. |
| Output | `app.py` ejecutable y salida de cuatro casos del verificador. |

**Prompt individual:** no esta guardado en el repositorio; no atribuyo un prompt reconstruido a Amanda.

## 4. Decisiones tecnicas propuestas

- Usar FastAPI para declarar las rutas y producir las respuestas HTTP.
- Validar el cuerpo JSON en la frontera de la API y devolver el estado semantico correspondiente.
- Separar el endpoint de estado del endpoint de eco para que cada contrato se pueda verificar por separado.

Estas decisiones se derivan del contrato del cuaderno. Amanda debe confirmar que describen su trabajo y agregar su reflexion personal.

## 5. Hallazgos y correcciones pendientes

- El cuaderno guardado no contiene la salida de la celda de verificacion.
- La celda inicial de `app.py` sigue siendo un esqueleto; no demuestra las cuatro rutas.
- Pendiente: ejecutar la sesion 01 en Colab, guardar el resultado del verificador y completar la reflexion sobre el error que aparecio y como se corrigio.

## 6. Evidencia

- Cuaderno: `laboratorios/sesion01/sesion01_laboratorio.ipynb`.
- Verificador: `laboratorios/verificar.py`.
- Bitacora registrada: `auditorias/auditoria_sesion01.md`.
- **Firma digital de Amanda:** pendiente de su confirmacion.
