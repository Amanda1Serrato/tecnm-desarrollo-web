# Bitácora de la Sesión 33 — Servidores ASGI / WSGI en Producción (Uvicorn / Nginx)

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Amanda Ideth Serrato Carmona]  
**Matrícula:** [23531056]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [07/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu configuración de producción se verá así

> Logré crear los tres archivos de configuración para preparar mi aplicación FastAPI para producción. Gunicorn utiliza la fórmula de trabajadores 2 * CPU + 1, Nginx funciona como proxy inverso y el script start.sh inicia la aplicación sin utilizar --reload.

```text
[%%writefile gunicorn_conf.py
import multiprocessing

# Número de workers según los núcleos disponibles
workers = 2 * multiprocessing.cpu_count() + 1

# Clase de worker compatible con FastAPI
worker_class = "uvicorn.workers.UvicornWorker"

# Dirección y puerto de la aplicación
bind = "127.0.0.1:8000"

# Tiempo máximo de espera
timeout = 120

# Mostrar registros de acceso y errores
accesslog = "-"
errorlog = "-"
loglevel = "info"]

✅ Gunicorn usa la fórmula de workers
✅ Nginx hace proxy y limita el cuerpo
✅ Arranque de producción sin reload
------------------------------------------------------------------------------
RESULTADO: 3/3 comprobaciones correctas. ¡Resultado logrado!

✅ La fórmula de workers es la esperada
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!
```

## 2. Criterios de aceptación

- [x] Gunicorn usa la fórmula de workers
- [x] Nginx hace proxy y limita el cuerpo
- [x] Arranque de producción sin reload
- [x] La fórmula de workers es la esperada

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | [Python 3 y FastAPI, utilizando Gunicorn, Uvicorn y Nginx para configurar una aplicación en producción.] |
| **Rol** | [Actuar como especialista en desarrollo y configuración de servidores web para aplicaciones FastAPI.] |
| **Especificación** | [Crear la configuración de Gunicorn con la fórmula de workers, configurar Nginx con proxy inverso, gzip y límite de tamaño del cuerpo, y preparar un script de arranque sin --reload.] |
| **Output** | [Entregar los archivos gunicorn_conf.py, nginx.conf y start.sh, listos para ejecutar y verificar.] |

### Prompt que utilicé

```text
[Entregar los archivos gunicorn_conf.py, nginx.conf y start.sh, listos para ejecutar y verificar.
Mensaje que se utiliza Actúa como especialista en desarrollo web con Python y FastAPI.
Necesito configurar mi aplicación para producción utilizando Gunicorn, Uvicorn y Nginx.
Crea tres archivos:
1. gunicorn_conf.py: calcula los workers con la fórmula 2 * CPU + 1 y utiliza UvicornWorker.
2. nginx.conf: configura un proxy inverso hacia la aplicación, activa gzip, escucha en el puerto 80 y limita el tamaño del cuerpo.
3. start.sh: inicia Gunicorn en modo producción sin utilizar --reload.
Entrega el código completo de cada archivo y asegúrate de que cumpla con los criterios de verificación.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
  Elegí separar la configuración en tres archivos para que cada uno tuviera una función específica. Gunicorn administra los trabajadores, Nginx recibe y distribuye las solicitudes y el script start.sh permite iniciar la aplicación de manera sencilla.
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
  Validé en Nginx el tamaño máximo de las solicitudes y la configuración del proxy. La lógica de negocio permanece dentro de FastAPI, donde se procesan las solicitudes y se realizan las validaciones correspondientes.
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
  Mejoraría la documentación de los endpoints, agregaría información sobre las respuestas HTTP y mantendría una configuración clara para facilitar que otros desarrolladores puedan utilizar la API.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?Durante la revisión tuve que prestar atención a la fórmula de workers y a la configuración de Nginx, porque los archivos debían contener exactamente los elementos solicitados por el verificador.
- ¿Qué aprendiste al corregirlo?Aprendí que no es suficiente con crear los archivos, sino que también deben cumplir con las condiciones técnicas establecidas. Comprendí mejor cómo trabajan juntos Nginx, Gunicorn y Uvicorn.
- ¿Qué harías distinto la próxima vez?Primero revisaría todos los requisitos del contrato y después implementaría cada archivo por separado. También ejecutaría las verificaciones después de cada cambio para encontrar los errores más fácilmente.

> 

## 6. Evidencia

- **Commit:** [[enlace al commit](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion33.md)]
- **Cuaderno ejecutado:** [[enlace al cuaderno en tu fork](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/blob/main/auditorias/sesion33_laboratorio.ipynb)]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion33.html

---
**Firma digital:** [Amanda1Serrato]
