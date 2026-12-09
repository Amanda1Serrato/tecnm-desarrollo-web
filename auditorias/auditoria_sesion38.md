# Bitácora de la Sesión 38 — Tareas en Segundo Plano (Background Tasks) Asíncronas

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Amanda Ideth Serrato Carmona]  
**Matrícula:** [23531056]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [09/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu tarea en segundo plano se verá así

> Implementé una API utilizando FastAPI y BackgroundTasks para procesar reportes en segundo plano. La aplicación recibe un correo electrónico y responde inmediatamente con el código HTTP 202. Después permite consultar el estado de la tarea y guarda el correo procesado en el archivo reportes.log.

```text
[==============================================================================
##VERIFICACIÓN DEL RESULTADO · 3 casos · app.py
==============================================================================
✅ 01. El reporte se acepta de inmediato
✅ 02. La tarea se consulta por id
✅ 03. Una tarea inexistente es 404
------------------------------------------------------------------------------
RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

✅ El trabajo quedó registrado en el log
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!

✅ Se usa BackgroundTasks
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!]
```

## 2. Criterios de aceptación

- [x] El reporte se acepta de inmediato → HTTP 202
- [x] La tarea se consulta por id → HTTP 200
- [x] Una tarea inexistente es 404 → HTTP 404
- [x] El trabajo quedó registrado en el log
- [x] Se usa BackgroundTasks

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | [Utilicé Python, FastAPI y Google Colab para desarrollar una API con tareas en segundo plano.] |
| **Rol** | [La IA asumió el papel de desarrollador experto en Python, FastAPI y programación asíncrona.] |
| **Especificación** | [Crear un reporte mediante POST /api/reportes, responder con HTTP 202, generar un identificador, guardar el correo en reportes.log y permitir consultar su estado mediante GET. Las tareas inexistentes deben responder HTTP 404.] |
| **Output** | [Archivo app.py con las rutas, modelos, manejo de tareas y procesamiento mediante BackgroundTasks.] |

### Prompt que utilicé

```text
[yúdame a implementar una API que procese reportes
en segundo plano utilizando BackgroundTasks.La ruta POST /api/reportes debe recibir un correo
electrónico y responder con HTTP 202, un tarea_id
y el estado en_proceso. La tarea debe guardar el correo en reportes.log
y cambiar su estado a completado.yúdame a implementar una API que procese reportes
en segundo plano utilizando BackgroundTasks. La ruta POST /api/reportes debe recibir un correo
electrónico y responder con HTTP 202, un tarea_id
y el estado en_proceso. La tarea debe guardar el correo en reportes.log
y cambiar su estado a completado.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?Elegí utilizar un diccionario para almacenar los identificadores y estados de las tareas, porque así puedo consultar fácilmente cada reporte y saber si todavía está en proceso o ya terminó. También utilicé BackgroundTasks para ejecutar el trabajo después de responder la solicitud.
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?Validé que la solicitud recibiera un correo electrónico y que las rutas respondieran con los códigos HTTP correspondientes. La lógica de negocio se encarga de procesar el reporte, guardar el correo en el archivo de registro y actualizar el estado de la tarea.
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?Mejoraría la documentación de las rutas y agregaría ejemplos de las respuestas para que otros desarrolladores pudieran comprender cómo utilizar la API. También utilizaría una base de datos para conservar los estados de las tareas aunque el servidor se reinicie.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?Uno de los aspectos que tuve que revisar fue que el estado de la tarea cambiara correctamente de en_proceso a completado y que el correo quedara guardado en el archivo reportes.log.
- ¿Qué aprendiste al corregirlo?Aprendí que las tareas en segundo plano permiten responder rápidamente al usuario sin tener que esperar a que termine todo el procesamiento. También comprendí que es importante actualizar el estado de cada tarea y comprobar que el trabajo realmente se haya realizado.
- ¿Qué harías distinto la próxima vez?La próxima vez revisaría primero el funcionamiento de cada ruta y organizaría mejor el almacenamiento de las tareas. También agregaría un manejo de errores más completo para evitar problemas durante el procesamiento de los reportes.

> 

## 6. Evidencia

- **Commit:** [[enlace al commit](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/blob/main/auditorias/sesion38_laboratorio.ipynb)]
- **Cuaderno ejecutado:** [[enlace al cuaderno en tu fork](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion37.md)]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion38.html

---
**Firma digital:** [Amanda1Serrato]
