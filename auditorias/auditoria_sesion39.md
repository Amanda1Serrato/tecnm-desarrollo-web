# Bitácora de la Sesión 39 — Monitoreo, Métricas de Salud (/health) y Profiling Web

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Amanda Ideth Serrato Carmona]  
**Matrícula:** [23531056]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [09/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu healthcheck se verá así

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

```text
[==============================================================================

##VERIFICACIÓN DEL RESULTADO · 3 casos · app.py

==============================================================================

✅ 01. El servicio sano responde 200
✅ 02. El fallo simulado responde 503
✅ 03. Las métricas están disponibles

------------------------------------------------------------------------------

RESULTADO: 3/3 casos correctos. ¡Resultado logrado!]

```

## 2. Criterios de aceptación

- [x] El servicio sano responde 200 → HTTP 200
- [x] El fallo simulado responde 503 → HTTP 503
- [x] Las métricas están disponibles → HTTP 200

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | [Utilizaré Python 3.10 o superior y FastAPI para desarrollar una API de monitoreo en Google Colab.] |
| **Rol** | [Actuar como desarrollador backend especializado en APIs REST, monitoreo y verificación de servicios.] |
| **Especificación** | [Crear los endpoints GET /health y GET /api/metricas. El primero debe comprobar la conexión con la base de datos mediante SELECT 1 y responder 200 o 503. El segundo debe mostrar el tiempo activo y la versión de la API.] |
| **Output** | [Un archivo app.py funcional, con respuestas JSON y códigos HTTP correctos, compatible con el verificador de la Sesión 39.] |

### Prompt que utilicé

```text
[Actúa como desarrollador backend especializado en Python y FastAPI.
Ayúdame a crear una API de monitoreo en un archivo app.py.
Necesito implementar GET /health para comprobar la conexión
con SQLite mediante SELECT 1. Si el servicio está funcionando,
debe responder HTTP 200 con status "ok", db "ok" y version
"1.0.0". Si se simula un fallo, debe responder HTTP 503
con status "error" y db "error".
También necesito GET /api/metricas para mostrar el tiempo
que lleva activa la aplicación (uptime) y su versión.
Utiliza respuestas JSON, código organizado y compatible
con el verificador de la Sesión 39.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?Elegí trabajar con FastAPI en un solo archivo llamado app.py, porque para esta actividad era suficiente y me permitió organizar los endpoints de manera sencilla. También utilicé una función para comprobar la base de datos y evitar repetir código.
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?En el endpoint /health recibí el parámetro para simular un fallo y controlé el código HTTP que debía regresar. La comprobación de la base de datos mediante SELECT 1 quedó dentro de una función independiente. En /api/metricas calculé el tiempo activo de la aplicación y mostré su versión.
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?Agregaría documentación más detallada, pruebas automatizadas y métricas adicionales para que otros desarrolladores puedan consultar fácilmente el estado y rendimiento del servicio.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?En mi resultado final no se presentó ningún caso fallido, ya que los tres casos de verificación aparecieron correctamente en verde.
- ¿Qué aprendiste al corregirlo?Aprendí que no basta con que la aplicación esté ejecutándose; también es necesario comprobar que sus servicios y la conexión con la base de datos respondan correctamente. Además, comprendí la importancia de utilizar códigos HTTP adecuados, como 200 cuando todo funciona y 503 cuando existe un problema de disponibilidad.
- ¿Qué harías distinto la próxima vez?Revisaría cada endpoint por separado antes de ejecutar el verificador completo y agregaría más pruebas para detectar posibles errores desde el inicio.

> 

## 6. Evidencia

- **Commit:** [[enlace al commit](https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion39/sesion39_laboratorio.ipynb#scrollTo=V2DGkdkhi_qf)]
- **Cuaderno ejecutado:** [[enlace al cuaderno en tu fork](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion39.md)]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion39.html

---
**Firma digital:** [Amanda1Serrato]
