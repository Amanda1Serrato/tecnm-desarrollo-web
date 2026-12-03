# Bitácora de Requerimientos y Auditoría IA — Sesión 32
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Despliegue en la Nube (Render / Codespaces) y Env Vars  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [NAmanda Ideth Serrato Carmona]  
**Matrícula:** [23531056]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Lector manual de variables de entorno .env  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue leer y organizar correctamente las variables de entorno, ya que algunas son obligatorias para que la aplicación pueda funcionar. También tuve que tener cuidado de no mostrar información privada como las contraseñas y las claves secretas. Al principio podía ser complicado identificar qué hacer cuando una variable no estaba definida, por eso fue necesario agregar validaciones para evitar que la aplicación iniciara con una configuración incompleta.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python 3.11 y FastAPI para desarrollar una API con configuración centralizada mediante variables de entorno.|
| **Rol (R)** | Desarrollador backend especializado en APIs REST, configuración de aplicaciones y seguridad web. |
| **Especificación (E)** | Implementar un módulo config.py que lea DATABASE_URL y SECRET_KEY como variables obligatorias. ENTORNO tendrá el valor predeterminado dev y DEBUG será false. Crear una ruta GET /api/config que muestre únicamente información no sensible. También documentar las variables en .env.example y excluir .env mediante .gitignore. |
| **Output (O)** | Entregar los archivos config.py, app.py, .env.example y .gitignore, con código organizado, validaciones y protección de información privada. |

### 2.2 Prompt Estructurado
```text
[Ayúdame a realizar la Sesión 32 paso a paso con Python y FastAPI. Necesito crear los archivos `config.py`, `app.py`, `.env.example` y `.gitignore`, configurar correctamente las variables de entorno y proteger los datos sensibles. Explícame cómo ejecutar el código, corregir los errores y lograr que todas las pruebas del profesor pasen correctamente.]
```

---

## 3. Código Devuelto por el Modelo
```python
# Código devuelto por el LLM
%%writefile app.py
from fastapi import FastAPI
from config import cargar_config

app = FastAPI(title="Configuración segura")

# Cargar y validar la configuración al iniciar la aplicación.
configuracion = cargar_config()

@app.get("/api/config")
def obtener_configuracion():
    return {
        "entorno": configuracion["entorno"],
        "debug": configuracion["debug"]
    }

==============================================================================

## VERIFICACIÓN DEL RESULTADO · 1 casos · app.py

==============================================================================

✅ 01. La configuración no secreta se expone

------------------------------------------------------------------------------

RESULTADO: 1/1 casos correctos. ¡Resultado logrado!

✅ La configuración obligatoria falla rápido

------------------------------------------------------------------------------

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!

✅ Variables documentadas
✅ .env fuera del repositorio

------------------------------------------------------------------------------

RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!

```

---

## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de disponibilidad pública de endpoint en la nube

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> Al revisar el código comprendí que una de las principales fallas de seguridad que debía evitar era mostrar información privada en las respuestas de la API. También era importante validar que las variables obligatorias estuvieran definidas antes de iniciar la aplicación. Para corregirlo agregué validaciones en la función cargar_config(), que generan un error cuando falta DATABASE_URL o SECRET_KEY. Además, configuré la ruta GET /api/config para devolver solamente el entorno y el modo de depuración, evitando exponer las claves secretas. De esta manera mejoré la seguridad y evité que la aplicación trabajara con una configuración incompleta.

---
**Firma digital:** [Amanda1Serrato]
